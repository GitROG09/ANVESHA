# IoT Kit Detector Clean Dataset Report

This document outlines the final leakage-resolution pass applied to the filtered IoT Kit dataset.

## 1. Resolution of Data Leakage
The initial filtering pass on the source dataset identified that 3 base source images had augmented variants scattered across the `train`, `valid`, and `test` splits. Because we excluded 943 images that contained none of the 4 target classes (`Photoresistor`, `UNO_R3`, `Breadboard`, `Wire`), 2 of those leaky groups were completely dropped from the subset. 

This left exactly **1 active leakage group** in the filtered subset.

### Leakage Resolution
*   **Base Image Group:** `IMG_20230919_153423_jpg`
*   **Split Distribution:** 42 augmented variants existed in `train`, and 1 variant leaked into `test`.
*   **Action Taken:** To prevent test contamination, the 1 variant in the `test` split was reassigned to `train`, matching the majority split of its base family.

## 2. Validation Results
The cleaned dataset was strictly validated. Every copied YOLO label file was parsed to ensure:
*   **Invalid Lines:** 0
*   **Out of Bounds Bounding Boxes (x, y < 0 or > 1):** 0
*   **Invalid Class IDs:** 0 (All IDs map strictly to 0, 1, 2, or 3).
*   **Missing Labels:** 0 (Every image has a corresponding `.txt` label file).
*   **Remaining Cross-Split Leakage:** 0 (No base image family appears in more than one split).

## 3. Final Split Counts
| Split | Original Filtered Subset | Cleaned Dataset |
| :--- | :--- | :--- |
| **Train** | 2,138 | 2,139 (+1 resolved from test) |
| **Valid** | 12 | 12 |
| **Test** | 11 | 10 (-1 resolved to train) |

## 4. Final Class Annotations
The total counts of bounding boxes across all splits:
*   **Photoresistor (ID 0):** 1,152
*   **UNO_R3 (ID 1):** 973
*   **Breadboard (ID 2):** 936
*   **Wire (ID 3):** 2,770

## 5. Remaining Limitations
1.  **Imbalanced Splits:** After removing non-relevant images and resolving leakage, the `valid` (12 images) and `test` (10 images) splits are extremely small. These splits contain very little diversity and will cause evaluation metrics to be highly volatile.
2.  **Visual Localization Only:** The dataset provides geometric bounding boxes but no semantic topological relationships (e.g., LDR plugged into A0). It cannot be used to verify the electrical logic of the ANVEṢHA verification engine.

---

## SUMMARY

ORIGINAL FILTERED
Train: 2138
Valid: 12
Test: 11

FINAL CLEANED
Train: 2139
Valid: 12
Test: 10

TARGET ANNOTATIONS
Photoresistor: 1152
UNO_R3: 973
Breadboard: 936
Wire: 2770

LEAKAGE GROUPS RESOLVED: 1
REMAINING LEAKAGE: 0
INVALID ANNOTATIONS: 0
