# RideGuard

**Vehicle-side helmet verification and rider guidance for two-wheelers**

RideGuard aims to check whether a rider is wearing a helmet before the motorcycle starts. A camera on the bike would face the rider, so family members sharing a motorcycle could each use their own helmet without fitting sensors, batteries or tags.

The project focuses on rural and semi-urban routes in India where roadside checks may be infrequent. A reminder at departure gives the rider time to put on a helmet before entering traffic.

> **Status: Indoor bench prototype.** The team demonstrated a laptop classifier and simulated starter control with an ESP32 and relay. No live motorcycle test has taken place.

## What the camera sees

| No person | Rider without a helmet | Rider wearing a helmet |
|:---:|:---:|:---:|
| ![Empty scene](RideGuard-Samples/images/no_person/no_person_01.png) | ![Rider without a helmet](RideGuard-Samples/images/no_helmet/no_helmet_01.png) | ![Rider wearing a helmet](RideGuard-Samples/images/helmet/helmet_01.png) |
| Wait for a rider | Prompt the rider to put on a helmet | Check whether starting can be authorised |

The images are crops from our [recorded demonstration](https://youtu.be/qOkW0WB7Pwc). The headings describe what a human sees. The last row describes the proposed response.

## Try the offline sample replay

From the repository root, run these commands with Python 3.8 or later. No camera, model weights, hardware or third-party packages are required.

~~~bash
python RideGuard-Samples/check_samples.py
python RideGuard-Samples/check_samples.py --replay
~~~

The first command checks the three images against the [manifest](RideGuard-Samples/labels.csv). Replay compares manual labels with predictions recorded during the original demonstration. It does not run fresh inference or operate a relay.

~~~text
21s  expected=no_person  recorded=no_helmet  MISMATCH
24s  expected=no_helmet  recorded=no_helmet  MATCH
31s  expected=helmet  recorded=helmet  MATCH
~~~

**Why is there a mismatch?** At 21 seconds in the source recording, the camera shows an empty scene but the classifier still reports No Helmet. Both states would withhold starter approval, but the wrong label could prompt a rider who is no longer there. We need to test more empty backgrounds and transitions.

See the [sample documentation](RideGuard-Samples/README.md) for image preparation and provenance. Keep these examples separate from any independent evaluation.

## How the prototype works

1. **Capture.** OpenCV reads a laptop webcam frame and prepares a 224 × 224 image.
2. **Classify.** An Ultralytics YOLOv8n-cls model scores the entire frame. The application displays the highest-scoring class and its confidence.
3. **Simulate.** The laptop sends an ON or OFF command when the output state changes. An ESP32 switches a relay on the bench to simulate the starter signal.

The classifier does not verify chin-strap fastening, helmet certification or rider identity.

## Validation results

We trained the classifier on 528 images over 10 epochs. It matched **144 of 144 labels (100%)** on the indoor validation split. Rows show the reference class and columns show predictions.

| Actual class | No person | No helmet | Helmet |
|---|---:|---:|---:|
| No person | 50 | 0 | 0 |
| No helmet | 0 | 46 | 0 |
| Helmet | 0 | 0 | 48 |

This result applies only to that split. The live error above shows why we need separate tests with unfamiliar riders, new locations, rain, glare and low light.

## Proposed motorcycle design

A camera below the left mirror would send frames to a Raspberry Pi Zero 2 W under the seat for local processing. The design would require a fresh, valid helmet result before enabling the starter. The rider would still operate the starter manually.

**Start-only rule:** RideGuard must never interrupt a running engine. A blocked lens, stale frame or camera fault should prevent a new approval and prompt a retry. These safeguards require testing before vehicle integration.

Optional spoken directions and hazard alerts could reduce screen glances. Navigation would operate independently of starter authorisation.

## Estimated prototype cost

| Component or service | Estimate per unit |
|---|---:|
| Raspberry Pi Zero 2 W | ₹2,250 |
| Camera Module 2 | ₹1,500 |
| Starter interface | ₹1,500 |
| Storage and mounting | ₹1,000 |
| Assembly and installation | ₹750 |
| **Total** | **₹7,000** |

This estimate excludes infrared hardware, electric vehicle integration and optional audio upgrades.

## Next tests

- Compare laptop and Pi predictions on identical frames. Measure decision time and missed detections.
- Check whether a helmet held in hand or worn by a passenger can trigger a false approval.
- Test camera faults and lens obstruction on the bench. Evaluate near-infrared illumination after an eye-safety review.
- Start a rural pilot with reminders only. Compare observed helmet use before and during the pilot at the same sites and times.

## Team

**Kabilan A, Mohammed Yunus K and Nishanth P**  
Department of Electronics and Communication Engineering  
Sri Sairam Engineering College, Chennai, India

Road Safety Innovation Challenge and Hackathon 2027  
Theme 2 — Protecting Two-Wheeler Riders and Pedestrians
