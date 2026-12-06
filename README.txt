Databases Project 3: Simplified Version of Join and Aggregation Algorithms
Andrew Bugbee
901017334

Section 1: compile & execute code

I completed my project in Python, and doesn't have any packages or dependencies
to consider apart from the standard library.
The Project3Dataset-A and Project3Dataset-B folders must be directly in the
working directory, not inside the Project3Dataset folder.
The program is run from the submission folder's directory using:
python main.py

Section 2: Functionality

All parts of the code that I have tested work correctly.

Section 3: 

I chose to implement all three problems in this project for extra credit.

The hash-based join, block-level nested-loop join, and hash-based aggregation
operators were split into their own files, and all use the same dataset.py
module for processing the dataset. main.py reads commands and calls the respective operator.

Hash join buckets were selected using RandomV % 50, and each bucket stores records in
the order they were inserted.

To calculate SUM and AVG, a running sum and count for all records in the selected dataset is kept in a dictionary
with name as the key.