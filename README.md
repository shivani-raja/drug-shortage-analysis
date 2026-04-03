
# FDA Drug Shortage Analysis

Drug shortages 

## About the data

Data is obtained from the OpenFDA API.
The dataset represents a snapshot of the current status of drug availability in the United States.

In the analysis we assume drugs with status of 'Unavailable' or 'Limited Availability' are facing drug shortage.

An NDC typically looks like:

12345-6789-01

It has 3 parts:

1. Labeler Code
Identifies the manufacturer
Assigned by the U.S. Food and Drug Administration
2. Product Code
Identifies:
drug formulation
strength
dosage form
3. Package Code
Identifies:
package size
packaging type (bottle, blister pack, etc.)

## How to use this app

You can view the app live at:

Alternatively, if you wish to run the app locally:

1. Clone the repo to your local machine.
2. Create a venv and install dependencies from `requirements-txt`. 
3. Run `app.py` to view the output.
