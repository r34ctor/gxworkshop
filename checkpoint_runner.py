import great_expectations as gx
import pandas as pd

# Create the data frame from the CSV file. Update the path to the CSV file as needed.
df = pd.read_csv(
    "data/taxi_data_raw.csv"
)

context = gx.get_context(mode="file")

# Get the Checkpoint that was created in the workshop_setup.py file
checkpoint = context.checkpoints.get("first_checkpoint")

# Run the Checkpoint, passing in the data frame as a parameter
checkpoint.run(batch_parameters={"dataframe": df})