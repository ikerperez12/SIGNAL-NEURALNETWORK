# SIGNAL-NEURALNETWORK

This repository contains utilities and configuration files for a neural
network project on traffic sign detection. Datasets are **not** included
in this repository due to their size. The expected directory structure is
as follows:

```
SIGNAL-NEURALNETWORK/
├── data/
│   ├── traffic_sign_yolo/
│   │   ├── images/{train,val,test}
│   │   ├── labels/{train,val,test}
│   │   └── traffic_sign.yaml
│   └── gtsrb/
├── scripts/
│   └── qa_dataset.py
```

## Dataset download

1. Obtain the YOLO formatted traffic sign dataset from Kaggle. Place the
   extracted folders under `data/traffic_sign_yolo` so that `images/` and
   `labels/` exist inside that directory.
2. Optionally download the GTSRB dataset for classification baselines and
   place it under `data/gtsrb`.

## Setup

Install the Python packages used by the helper scripts:

```bash
pip install -r requirements.txt
```

## Quality assurance script

The `scripts/qa_dataset.py` script performs basic checks on the YOLO
training data. It searches for duplicate images, identifies missing
labels and removes orphan label files. Images without a label are moved
to an `images/unlabelled/` folder for potential pseudo-labelling. By
default it expects the dataset at `data/traffic_sign_yolo`, but another
path can be provided via the `--dataset` argument.
=======
## Quality assurance script

The `scripts/qa_dataset.py` script performs basic checks on the YOLO
training data: it searches for duplicate images, missing labels and
orphaned label files. By default it expects the dataset at
`data/traffic_sign_yolo` but another path can be provided via the
`--dataset` argument.

Run it with:

```bash
python scripts/qa_dataset.py --dataset data/traffic_sign_yolo
```

Reports will be written to `data/traffic_sign_yolo/qa/`.

