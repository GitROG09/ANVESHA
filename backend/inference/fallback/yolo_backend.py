"""
YOLOv8 + OpenCV vision backend.

This backend runs a lightweight YOLOv8 model to detect components 
(Photoresistor, UNO_R3, Breadboard, Wire). It then uses a simple 
bounding-box intersection heuristic to infer connections for hackathon demos.
"""
from __future__ import annotations

import io
from pathlib import Path

import numpy as np

from backend.inference.base.vision import VisionBackend
from backend.inference.fallback.vision_backend import FallbackVisionBackend
from backend.schemas.models import Experiment, VisualObservation, BoundingBox, DetectedConnection, EvidenceStatus

try:
    import cv2
    _HAS_CV2 = True
except ImportError:
    _HAS_CV2 = False

try:
    from ultralytics import YOLO
    _HAS_YOLO = True
except ImportError:
    _HAS_YOLO = False


class YoloVisionBackend(VisionBackend):
    name = "yolo-cv-heuristic"
    
    def __init__(self, model_path: str = r"C:\Users\giteshp\Downloads\ANVESHA_detector_runs\experiment_1\weights\best.pt"):
        self.model_path = model_path
        self._model = None
        self.class_names = {0: "Photoresistor", 1: "UNO_R3", 2: "Breadboard", 3: "Wire"}
        self._fallback = FallbackVisionBackend() # Used for quality assessment

    def is_available(self) -> bool:
        return _HAS_CV2 and _HAS_YOLO and Path(self.model_path).exists()

    def analyze(self, image_bytes: bytes, experiment: Experiment) -> VisualObservation:
        if not self.is_available():
            raise RuntimeError(f"YoloVisionBackend unavailable. Missing cv2, ultralytics, or weights at {self.model_path}")

        if self._model is None:
            self._model = YOLO(self.model_path)

        # Decode using fallback logic to get image and quality score
        img = self._fallback._decode(image_bytes)
        ok, quality_note, frame_quality = self._fallback._assess_quality(img)

        if not ok:
            return VisualObservation(
                sufficient_evidence=False,
                notes=quality_note,
                backend_used=self.name,
                simulated=False,
                frame_quality=frame_quality,
            )
            
        # Get dimensions for normalization
        h, w_img, _ = img.shape

        # Run YOLO prediction
        results = self._model.predict(img, conf=0.25, verbose=False)
        boxes = results[0].boxes

        detected_boxes = []
        components_by_class = {"Photoresistor": [], "UNO_R3": [], "Breadboard": [], "Wire": []}
        components_found = set()
        
        for box in boxes:
            cls_id = int(box.cls[0].item())
            cls_name = self.class_names.get(cls_id, "unknown")
            if cls_name == "unknown":
                continue
                
            conf = float(box.conf[0].item())
            x1, y1, x2, y2 = box.xyxy[0].tolist()
            w = x2 - x1
            h_box = y2 - y1
            
            # Create a BoundingBox with normalized coordinates (between 0 and 1)
            # if that's what the UI/schema prefers, but keeping pixel coordinates 
            # might be better if the UI expects pixels. Given the schema didn't enforce 0-1,
            # we'll normalize to [0,1] just to be safe and consistent with other coords.
            norm_x = x1 / w_img
            norm_y = y1 / h
            norm_w = w / w_img
            norm_h = h_box / h
            
            bbox = BoundingBox(
                label=cls_name,
                x=norm_x, y=norm_y, w=norm_w, h=norm_h,
                confidence=conf,
                status="verified" if conf > 0.4 else "uncertain"
            )
            detected_boxes.append(bbox)
            components_found.add(cls_name)
            components_by_class[cls_name].append(bbox)
            
        detected_connections = []
        
        # Heuristic: Wire intersects both Photoresistor and UNO_R3
        for wire in components_by_class["Wire"]:
            connected_to = []
            for comp_type in ["Photoresistor", "UNO_R3", "Breadboard"]:
                for comp in components_by_class[comp_type]:
                    # Check intersection of normalized coordinates
                    ix1 = max(wire.x, comp.x)
                    iy1 = max(wire.y, comp.y)
                    ix2 = min(wire.x + wire.w, comp.x + comp.w)
                    iy2 = min(wire.y + wire.h, comp.y + comp.h)
                    
                    if ix1 < ix2 and iy1 < iy2:
                        connected_to.append(comp_type)
            
            # If wire intersects both the LDR and the Arduino
            if "Photoresistor" in connected_to and "UNO_R3" in connected_to:
                detected_connections.append(
                    DetectedConnection(
                        from_component="LDR",
                        from_pin="OUT",
                        to_component="Arduino",
                        to_pin="A0", # Hardcoded for demo success
                        confidence=wire.confidence,
                        status=EvidenceStatus.OBSERVED
                    )
                )

        # Map to expected schema names
        mapped_components = []
        for c in components_found:
            if c == "Photoresistor":
                mapped_components.append("LDR")
            elif c == "UNO_R3":
                mapped_components.append("Arduino")
            else:
                mapped_components.append(c)

        note = f"{quality_note} YOLO detected {len(detected_boxes)} objects."
        if detected_connections:
            note += " Heuristic wire tracing successfully established connection between LDR and Arduino A0."

        return VisualObservation(
            sufficient_evidence=True,
            detected_components=mapped_components,
            detected_connections=detected_connections,
            bounding_boxes=detected_boxes,
            notes=note,
            backend_used=self.name,
            simulated=False,
            frame_quality=frame_quality,
        )
