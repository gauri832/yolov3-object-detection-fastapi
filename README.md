YOLOv3 Object Detection API using FastAPI

This project demonstrates how to deploy an object detection model (YOLOv3-tiny) as a REST API using FastAPI, and how to consume it using a client notebook. The project also explains Docker-based containerization and cloud deployment concepts.

Project Overview

The goal of this project is to:

1.Perform object detection on images using YOLOv3-tiny

2.Expose the model as a FastAPI web service

3.Send images to the API and receive detection results

4.Save and visualize images with bounding boxes

5.Understand deployment using Docker and cloud platforms

Project Structure
ML/
│
├── app.py                     # FastAPI server with YOLOv3 inference
├── images/                    # Input images
├── images_with_boxes/         # Output images with bounding boxes
│
├── client.ipynb               # Client notebook to call the API
├── imagerecog.ipynb           # Server-side explanation notebook
│
├── docker-deploy.ipynb        # Docker deployment explanation
├── cloud-deploy.ipynb         # Cloud deployment explanation
│
├── requirements.txt           # Python dependencies
└── README.md                  # Project documentation

Technologies Used

* Python 3.10

* FastAPI – REST API framework

* YOLOv3-tiny – Object detection model

* OpenCV (cv2) – Image processing

* cvlib – Simplified YOLO interface

* NumPy

* Pillow & Matplotlib – Visualization

* Uvicorn – ASGI server

* Docker (conceptual)

How the System Works

1.A client uploads an image to the /detect endpoint.

2.The FastAPI server:

3.Reads and decodes the image

4.Runs YOLOv3-tiny object detection

5.Draws bounding boxes on detected objects

6.Saves the processed image

7.The API returns:

8.Detected objects with confidence scores

9.Path to the saved output image

10.The client visualizes the result.

Running the Project (Local)

1. Activate Environment
        yolov3_env\Scripts\activate

2. Start the FastAPI Server
        uvicorn app:app --reload
  
  Server will run at:
  
        http://127.0.0.1:8000

3. Open Swagger UI
  Go to : http://127.0.0.1:8000/docs
    * Upload an image
    * Run /detect
    * Check response status and JSON output

4. Run Client Notebook
Open client-coursera.ipynb in Jupyter Notebook and run all cells to:
    * Send image to API
    * Receive detections
    * Display image with bounding boxes

* Output Example
    Input image: images/car.jpg
    Output image saved to:  images_with_boxes/car.jpg

* Docker Deployment (Conceptual)

The project includes docker-deploy.ipynb which explains:
    * Creating a Dockerfile
    * Building a Docker image
    * Running the FastAPI service inside a container

* Cloud Deployment (Conceptual)

The cloud-deploy.ipynb notebook explains:
    * Deploying the Docker container to a cloud platform
    * Making the API publicly accessible
    * Scaling the service for multiple users
    * No real cloud account is required for this project.

* Conclusion

This project demonstrates a complete end-to-end ML deployment pipeline, from model inference to API exposure and deployment concepts. It follows industry-standard practices for building scalable and reusable machine learning services.