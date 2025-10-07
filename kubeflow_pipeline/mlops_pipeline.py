import kfp
from kfp import dsl

# Component 1: Data Processing
@dsl.component(
    base_image="muhammedrasin/cancer-pred-app:latest"
)
def data_processing_op():
    import subprocess
    subprocess.run(["python", "src/data_processing.py"], check=True)

# Component 2: Model Training
@dsl.component(
    base_image="muhammedrasin/cancer-pred-app:latest"
)
def model_training_op():
    import subprocess
    subprocess.run(["python", "src/model_training.py"], check=True)

# Define Pipeline
@dsl.pipeline(
    name="MLOps Pipeline",
    description="End-to-end MLOps Pipeline for Cancer Prediction",
)
def mlops_pipeline():
    data_task = data_processing_op()
    model_task = model_training_op().after(data_task)

# Compile Pipeline
if __name__ == "__main__":
    kfp.compiler.Compiler().compile(
        pipeline_func=mlops_pipeline,
        package_path="mlops_pipeline.yaml"
    )
