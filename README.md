# RideGuard sample images

RideGuard checks whether a motorcycle rider is wearing a helmet before starting. These three examples show the classes used by the indoor prototype. They are intended for reviewing the input format and debugging class labels.

| No person | Rider without a helmet | Rider wearing a helmet |
|:---:|:---:|:---:|
| ![Empty camera view](images/no_person/no_person_01.png) | ![Rider without helmet](images/no_helmet/no_helmet_01.png) | ![Rider wearing helmet](images/helmet/helmet_01.png) |
| no_person | no_helmet | helmet |

## Quick start

Run these commands inside this directory with Python 3.8 or later. No extra packages, network, camera or relay are required.

~~~sh
python check_samples.py
python check_samples.py --replay
~~~

The first command checks file integrity, class folders and image dimensions. Replay mode compares the manual labels with predictions recorded in the original video. It does not run a model or operate a starter.

## What the recording shows

| Time in team demo | Manual label | Original display |
|---|---|---|
| 00:21 | no_person | no_helmet |
| 00:24 | no_helmet | no_helmet |
| 00:31 | helmet | helmet |

The empty scene is a known failure case. The classifier displayed No Helmet even though no rider was visible. The manual label reflects the scene. The recorded predictions came from the full webcam view, so inference on these crops may produce different results.

## Using the files

Each file is a 224 × 224 RGB PNG. We extracted frames from the RideGuard team’s indoor webcam demonstration, cropped out the window and prediction text, and resized each crop. The manifest in [labels.csv](labels.csv) includes zero-based source frame numbers, labels and SHA-256 checksums.

For a model check, use the image paths as inputs to your classifier and map its class names to the folder names above. Do not assume a numeric class order. This directory contains examples only. The full dataset, trained weights and project implementation belong in the main repository.

These images come from a single recording. Keep them separate from training and independent accuracy evaluation. They do not establish motorcycle or outdoor performance.

## Privacy

The no_helmet example shows an identifiable participant. Share or redistribute it only with the participant’s permission.
