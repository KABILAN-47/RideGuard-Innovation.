# RideGuard Dataset

The full dataset is too large for GitHub, so it is hosted on Google Drive.

**Full dataset (ZIP, about 3 GB):** [PASTE YOUR DRIVE LINK HERE]

**Sample images:** see the `samples/` folder in this repository.

## Classes

| Class | Meaning |
|-------|---------|
| Helmet | A person wearing a helmet is in front of the camera |
| No Helmet | A person without a helmet is in front of the camera |
| No Person | No person is in the camera view |

## Split used for training

- Training images: 528
- Validation images: 144

## Folder layout expected by the training script

```
dataset/
├── train/
│   ├── Helmet/
│   ├── No Helmet/
│   └── No Person/
└── val/
    ├── Helmet/
    ├── No Helmet/
    └── No Person/
```

Update the folder and class names above if yours are different.

## How to use

1. Download the ZIP from the Drive link above.
2. Extract it next to `train.py`.
3. Check the dataset path inside `train.py`, then run `python train.py`.
