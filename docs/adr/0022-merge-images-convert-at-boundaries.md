# Resolve whole images before translating detection coordinates

An image can have several boxes or none. Choose its complete row set on merge, then translate annotations at the YOLO or COCO boundary so that coordinates, negative examples and the user’s split survive format changes.

The new CSV wins conflicts by default. `--by-task` uses the highest task ID with new input winning ties. Deletions and evidence of reopening can suppress the old copy, and a blank winning split can inherit the old split. Combining boxes from conflicting versions could resurrect removed annotations. [Merge policy](../../cveta2/domain/merge.py) · [Merge cases](../../tests/test_merge.py)

YOLO export writes normalized centers and sizes and empty label files for negative images. COCO writes pixel rectangles with category and image IDs. Exporters reconcile owned files on rerun. YOLO import gets splits and class names from YAML, pairs predictions with source images and reads each image’s dimensions by default. The Python API can explicitly reuse the first size. [YOLO conversions](../../cveta2/application/use_cases/convert/yolo.py) · [COCO conversion](../../cveta2/application/use_cases/convert/coco.py) · [YOLO round trips](../../tests/test_convert_yolo.py) · [COCO cases](../../tests/test_convert_coco.py)

The shared contract defines split names, table projections, pixel corners, COCO rectangles and normalized YOLO coordinates. Sharing the arithmetic prevents different conversions of the same annotation in cveta2 and CY. The [conversion adapter](../../cveta2/domain/conversion.py) retains local diagnostics, image selection and export policy.
