import great_expectations as gx
import pandas as pd

df = pd.read_csv(
    "data/taxi_data_1.csv"
)

context = gx.get_context(mode="file")

checkpoint = context.checkpoints.get("first_checkpoint")

checkpoint.run(batch_parameters={"dataframe": df})