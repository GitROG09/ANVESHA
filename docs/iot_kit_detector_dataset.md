# IoT Kit Detector Dataset Report

This document details the inspection and filtering of the public IoT Kit dataset into a targeted subset suitable for training a localized object detector for ANVEṢHA LDR perception.

**Important**: This dataset is strictly for visual localization (bounding boxes) and cannot be used as a connection verifier or electrical logic evaluator.

## 1. Paths
- **Source Dataset Path:** `C:\Users\giteshp\Downloads\ANVESHA_LDR_Public_Dataset_Starter_Pack\IoT Kit Augmented.v2i.yolov8`
- **Exact Filtered Dataset Path:** `C:\Users\giteshp\Downloads\ANVESHA_LDR_Public_Dataset_Starter_Pack\iot_kit_anvesha_detector_subset`

## 2. Source Dataset Class Map
The original dataset contained 22 classes:
```
0: Breadboard, 1: Button, 2: Buzzer, 3: Infared_Sensor, 4: Keypad, 5: LCD, 6: LED, 7: LED_Matrix, 8: Number_LED, 9: Photoresistor, 10: Potentiometer, 11: Remote, 12: Resistor, 13: Rheostat, 14: Servo_Engine, 15: Thermistor, 16: Tool_Box, 17: Tool_Box_Tray, 18: UNO_R3, 19: USB_Cable, 20: Ultrasonic_Sensor, 21: Wire
```

## 3. Original Split Counts
- **Train:** 3,006 images
- **Valid:** 60 images
- **Test:** 38 images

## 4. Filtered Split Counts
Images were preserved in their original splits only if they contained at least one annotation belonging to the 4 target classes.
- **Train:** 2,138 images
- **Valid:** 12 images
- **Test:** 11 images

## 5. Target Class Counts
Annotations corresponding to the target components across all retained images:
- **Photoresistor (ID 0):** 1,152
- **UNO_R3 (ID 1):** 973
- **Breadboard (ID 2):** 936
- **Wire (ID 3):** 2,770

## 6. Annotation Counts & Validation
- **Total Original Annotations:** 29,974 bounding boxes checked.
- **Invalid Annotation Count:** 0. (All bounding boxes correctly mapped to `[0, 1]` ranges with positive width/height, and no bounding boxes breached image boundaries).
- **Excluded Image Count:** 943. (These images contained none of the 4 target components and were therefore safely discarded).

## 7. Duplicate/Leakage Findings
- **Data Leakage:** There are **3** base images that cross-pollinated between the `train`, `valid`, or `test` splits. While Roboflow exports usually isolate files, augmented versions of these 3 base source files inadvertently leaked across the partition boundaries.

## 8. Augmentation Observations
- **Augmented Source Images:** A total of **206** base images appear multiple times inside the dataset with different augmentation hashes appended to their filenames. This confirms that the 3,006 training images are artificially inflated via augmentation pipelines (e.g., rotation, noise, scaling) applied to a much smaller core set of unique physical photographs.

## 9. Limitations
1. **Visual Localization Only:** The dataset provides bounding boxes but absolutely no topological relationship or circuit grounding.
2. **Artificial Inflation:** The heavy use of augmentations (206 base files producing 3,006 training items) means the dataset diversity is significantly lower than the image count implies.
3. **Leakage Contamination:** The validation/test metrics during training will be slightly optimistic due to the 3 leaked base images.
4. **No Connection Verifier:** Training on this dataset will produce a model that highlights where components are, but it will *not* establish if an LDR is plugged into analog pin A0.

---

## SUMMARY

SOURCE
Train: 3006
Valid: 60
Test: 38

FILTERED
Train: 2138
Valid: 12
Test: 11

TARGET ANNOTATIONS
Photoresistor: 1152
UNO_R3: 973
Breadboard: 936
Wire: 2770

INVALID ANNOTATIONS: 0
EXCLUDED IMAGES: 943
