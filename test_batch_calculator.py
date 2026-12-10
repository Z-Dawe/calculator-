from batch_calculator import process_calculation

def test_batch_add():

				assert process_calculation("add", "5", "3") == ("OK", 8, "")
