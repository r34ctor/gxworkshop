# Import required modules from GX library.
import great_expectations as gx

# Create Data Context.
context = gx.get_context(mode="file")

# Connect to data.
# Create Data Source, Data Asset, Batch Definition, and Batch.
data_source = context.data_sources.add_pandas("pandas")
data_asset = data_source.add_dataframe_asset(name="pd dataframe asset")

batch_definition = data_asset.add_batch_definition_whole_dataframe("batch definition")

# Create Expectation.
expectation = gx.expectations.ExpectColumnValuesToBeBetween(
    column="passenger_count", min_value=1, max_value=6, severity="warning"
)
fare_amount_expectation = gx.expectations.ExpectColumnValuesToBeBetween(column="fare_amount", min_value=0.1, max_value=10000, severity="warning")
payment_type_expectation = gx.expectations.ExpectColumnValuesToBeInSet(column="payment_type", value_set=[1, 2, 3], severity="warning")

suite = context.suites.add(gx.ExpectationSuite(name="first_suite"))
suite.add_expectation(expectation)
suite.add_expectation(fare_amount_expectation)
suite.add_expectation(payment_type_expectation)

validation_definition = gx.ValidationDefinition(
    name="first_validation",
    suite = suite,
    data = batch_definition
)

context.validation_definitions.add(validation_definition)

action_list = [
    # This Action updates the Data Docs static website with the Validation
    #   Results after the Checkpoint is run.
    gx.checkpoint.UpdateDataDocsAction(
        name="update_all_data_docs",
    ),
]

checkpoint_name = "my_checkpoint"
checkpoint = gx.Checkpoint(
    name=checkpoint_name,
    validation_definitions=[validation_definition],
    actions=action_list,
    result_format={"result_format": "COMPLETE"},
)

context.checkpoints.add(checkpoint)