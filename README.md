# Blackbuck Behavioral Analysis using UAV Footage

## Project Overview
This project focuses on the automated behavioral analysis of Blackbucks (*Antilope cervicapra*) using aerial footage captured by UAVs (drones). By extracting trajectory data from video footage, we calculate kinematic features and utilize Deep Learning (LSTM) to classify complex social behaviors.

The goal is to automate the ethological study of these animals, providing insights into their social structure and interactions without invasive monitoring.

## Pipeline

1.  **Data Acquisition**: High-resolution drone footage of Blackbuck herds.
2.  **Object Detection & Tracking**: Extraction of bounding boxes and centroids for individual animals across frames.
3.  **Feature Engineering**: Calculation of kinematic metrics from trajectory data:
    *   **Velocity**: Speed and direction of movement.
    *   **Acceleration**: Rate of change in velocity.
    *   **Angular Velocity**: Rate of rotation/turning, crucial for identifying sharp turns in chases or fights.
4.  **Behavioral Classification**: An **LSTM (Long Short-Term Memory)** network processes the temporal sequence of these kinematic features to predict specific behaviors.

## Model & Behaviors

### Current Classifications
The model is currently trained to distinguish between:
*   **Mating**: Reproductive interactions.
*   **Fighting**: Agonistic interactions, typically between males.

### Future Developments
We are working on expanding the model to detect more granular behaviors:
*   **Chase**: High-speed pursuit behavior.
*   **Incursion**: An individual entering a territory or group.
*   **Female Forced to Stand**: A specific mating-related behavior where a male restricts a female's movement.

## Project Structure

```
Blackbuck
├── Data/
│   ├── Blackbuck Videos/   # Raw tracking data and videos
│   └── Behavior videos/    # Clips isolated by behavior
├── Ground Truth/           # Annotated data for training/validation
├── frames.py               # Video processing and frame extraction tools
├── bounding_box.ipynb      # Script to get the bounding box videos for annotations
└── README.md
```

## Requirements

*   Python 3.6+
*   Pandas (Data manipulation)
*   NumPy (Numerical calculations)
*   TensorFlow/Keras or PyTorch (LSTM implementation)
*   OpenCV (Video processing)

## Usage

1.  **Data Preparation**: Place raw tracking CSVs in the `Data/` directory.
2.  **Preprocessing**: Run scripts to calculate velocity and acceleration from raw coordinates.
3.  **Training**: Feed the processed sequences into the LSTM model.
4.  **Inference**: Use the trained model to predict behaviors on new tracking data.
