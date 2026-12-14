# Egocentric Hand Action Recognition

Academic computer vision project by **Raya Wattad and Nadin Takruri**, supervised by Prof. Jihad Elsana.

## Overview

This project explores recognition of fine-grained manual operations from first-person video, with applications in industrial maintenance, task monitoring and assistive systems. The work emphasizes custom dataset collection and realistic, multi-step workflows.

## Dataset

- Short video clips of approximately 3–7 seconds, captured using a head-mounted GoPro at Full HD (1920 × 1080).
- Eleven operation categories, including paired actions such as screw-in/screw-out and plug/unplug.
- Six device contexts: coffee machine, washing machine, microwave, electric heater, electric fan and electric toy.
- Individual actions and sequential maintenance workflows.

| Operation category | Examples |
| --- | --- |
| Screw | Screw-in, screw-out |
| Hammering | Hammering-in, hammering-out |
| Piping | Piping-in, piping-out |
| Cut | Cutting |
| Plug | Plug, unplug |
| Open–close | Open, close |
| Click | Button presses |
| Measure | Tape measure, ruler |
| Cover | Cover, uncover |
| Attach | Attach, detach |
| Lift | Lifting |

## Methodology

1. Define and annotate manual operations.
2. Capture first-person videos across devices and tools.
3. Index video files using relative paths.
4. Explore CNN-based spatial features and transformer-based temporal modeling for action recognition.
5. Study how individual actions form coherent maintenance workflows.

## Example workflow

A recorded coffee-machine maintenance sequence included opening the front door, unscrewing fasteners, detaching a component, lifting and attaching a replacement, securing it and closing the door. This example illustrates the temporal structure of the dataset, rather than an automated prediction result.

## Repository contents

- [src/video_paths.py](src/video_paths.py): portable adaptation of the original Colab video-path collection script.
- [tests/test_video_paths.py](tests/test_video_paths.py): new tests for the indexing utility.

## Usage

Python 3.9 or newer is sufficient for the included utility. From the repository root:

```bash
python src/video_paths.py /path/to/local/videos --output outputs/videos_info.txt
python -m unittest discover -s tests -v
```

The utility lists relative MP4 paths (case-insensitive) without uploading or copying video files.

## Scope and limitations

The academic report describes CNN and transformer approaches and dataset design, but the original model training code, checkpoints and numerical evaluation results were not supplied for this portfolio release. No accuracy or F1 score is claimed. The included code indexes videos; it does not train or run an action recognition model. Raw recordings, private links and the full academic report are excluded.

The original report contains unfinished per-device total placeholders, so aggregate dataset counts are not asserted here.

Future directions described in the report include expanding device coverage, exploring multiple camera perspectives and investigating real-time recognition.

## Credits

Joint academic project by Raya Wattad and Nadin Takruri.
