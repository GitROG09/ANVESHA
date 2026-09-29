# Public Dataset Inventory Report

This document reviews two public datasets downloaded as starter candidates for LDR perception work. 

**IMPORTANT NOTE:** These public datasets are strictly development and pre-training candidates. They are **not** ANVEṢHA ground-truth evaluation data. Their annotations provide only bounding boxes and do not establish semantic circuit connections (e.g., LDR → Arduino A0).

---

## Dataset 1: `Components Model.v9-v8.yolov8`

### 1. Dataset Structure
Standard YOLOv8 format with separated `train`, `valid`, and `test` directories containing `images/` and `labels/` subdirectories. Includes a `data.yaml` defining classes.

### 2. Image Counts
*   **Train:** 6,486 images
*   **Valid:** 801 images
*   **Test:** 220 images

### 3. Annotation Format
Standard YOLO bounding box format (`class_id center_x center_y width height`).

### 4. Exact Class Names
`Battery`, `Capacitor`, `Diode`, `Fuse`, `IC`, `Inductor`, `LDR`, `LED`, `Photodiode`, `Potentiometer`, `Resistor`, `Speaker`, `Switch`, `Thermistor`, `Transformator`, `Transistor`, `Trimpot`, `Varco` (18 classes total).

### 5. Relevant Class Counts
*   `LDR`: 534
*   `Photodiode`: 408
*   `Resistor`: 481
*   `Capacitor`: 475
*   `LED`: 527

### 6. Image Dimensions
Fixed at **640x640** pixels.

### 7. Image Type
These appear to be isolated component photographs or heavily cropped/processed images specifically targeting the electronic components themselves without their environmental context.

### 8-11. Presence of Required ANVEṢHA Elements
*   **LDR / Photoresistor:** **Yes** (`LDR` and `Photodiode` classes).
*   **Arduino UNO:** **No**.
*   **Breadboard:** **No**.
*   **Wire:** **No**.

### 12. Annotation Contents
**Bounding boxes only.** No connection information, graph structures, or relational data is provided.

### 13 & 14. Leakage and Duplicates
*   Cross-split duplicate image hashes: **0**. No obvious data leakage detected between train/valid/test via MD5 hashing.

### 15. Usefulness for ANVEṢHA
**Limited usefulness.** While this dataset provides bounding boxes for the "LDR" component, it lacks the contextual environment entirely (no breadboards, no wires, no Arduino). It can be used as supplementary pre-training data to help a model learn the visual texture of an LDR, but it cannot teach a model to identify components *on a breadboard* or distinguish wires.

---

## Dataset 2: `IoT Kit Augmented.v2i.yolov8`

### 1. Dataset Structure
Standard YOLOv8 format with `train`, `valid`, and `test` directories and a `data.yaml`.

### 2. Image Counts
*   **Train:** 3,006 images
*   **Valid:** 60 images
*   **Test:** 38 images

### 3. Annotation Format
Standard YOLO bounding box format (`class_id center_x center_y width height`).

### 4. Exact Class Names
`Breadboard`, `Button`, `Buzzer`, `Infared_Sensor`, `Keypad`, `LCD`, `LED`, `LED_Matrix`, `Number_LED`, `Photoresistor`, `Potentiometer`, `Remote`, `Resistor`, `Rheostat`, `Servo_Engine`, `Thermistor`, `Tool_Box`, `Tool_Box_Tray`, `UNO_R3`, `USB_Cable`, `Ultrasonic_Sensor`, `Wire` (22 classes total).

### 5. Relevant Class Counts
*   `Breadboard`: 936
*   `UNO_R3`: 973
*   `Photoresistor`: 1,152
*   `Wire`: 2,770
*   `Resistor`: 4,516
*   `LED`: 6,181

### 6. Image Dimensions
Fixed at **640x640** pixels.

### 7. Image Type
Augmented real photographs. The `.v2i` extension and the presence of context classes like `Tool_Box` and `Tool_Box_Tray` strongly suggest this is a heavily augmented dataset built from photographs of a physical IoT starter kit.

### 8-11. Presence of Required ANVEṢHA Elements
*   **LDR / Photoresistor:** **Yes** (`Photoresistor`).
*   **Arduino UNO:** **Yes** (`UNO_R3`).
*   **Breadboard:** **Yes** (`Breadboard`).
*   **Wire:** **Yes** (`Wire`).

### 12. Annotation Contents
**Bounding boxes only.** No connection information or schematic logic is provided.

### 13 & 14. Leakage and Duplicates
*   Cross-split duplicate image hashes: **0**. (However, given it is heavily augmented, different augmentations of the same base image might exist across splits; a pure pixel hash doesn't catch semantic leakage, though the strict MD5 shows 0 identical files).

### 15. Usefulness for ANVEṢHA
**Highly useful for texture and object localization pre-training.** This dataset contains all four foundational semantic anchors required by the LDR experiment (`Photoresistor`, `UNO_R3`, `Breadboard`, and `Wire`). It can be used to fine-tune a YOLO model (e.g., YOLOv8-Nano) to reliably draw bounding boxes around these elements in real space, overcoming the failures of zero-shot models and classical CV. 

**Critical limitations:** It does *not* contain connection annotations or pin-level grounding (e.g., "A0"). It cannot be used directly as ANVEṢHA ground truth to evaluate if the LDR is correctly wired to A0.

---

## Conclusion & Summary

*   Neither dataset can be used to evaluate ANVEṢHA's deterministic verifier because neither contains circuit logic or connection annotations.
*   **`IoT Kit Augmented`** provides an excellent starting point to train a lightweight, domain-specific object detector for LDR, Arduino, and Breadboard regions, resolving the semantic localization block identified in prior prototypes. 
*   Actual performance evaluation of the pipeline must still wait for independently gathered, physical photographs with connection-aware ground truth.
