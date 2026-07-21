# MapReduce Engine using Python - Sports Data Analysis

## Project Overview

This project demonstrates the implementation of a simple **MapReduce Engine** using Python. The input dataset contains different sports names, and the MapReduce 
process counts the occurrence of each sport using the Mapper, Partitioner, and Reducer stages.

The project simulates the basic working of the Hadoop MapReduce framework on a small dataset.

## Objective

The objective of this project is to understand the MapReduce programming model by processing sports data through different stages and generating the frequency of 
each sport.

## File Description

### main.py

Acts as the controller of the project.

Responsibilities:

- Reads the input file
- Splits the data into chunks
- Calls the Mapper
- Calls the Partitioner
- Calls the Reducer
- Displays the final output

### mapper.py

The Mapper reads each sport from the input file and converts it into an intermediate key-value pair.

### partitioner.py

The Partitioner distributes the intermediate key-value pairs using the hash function.
This ensures that all identical sports are processed by the same reducer.

### reducer.py

The Reducer groups identical sports together and calculates their total count.

### input.txt

Contains sports names used as input for the MapReduce process.

## Concepts Used

- MapReduce
- Mapper
- Partitioner
- Reducer
- Hash Function
- Key-Value Pairs
- Data Aggregation
- File Handling in Python

## Learning Outcomes

After completing this project, we learned:

- The working principle of MapReduce.
- How Mapper converts records into key-value pairs.
- How Hash Partitioning distributes data.
- How Reducer aggregates identical keys.
- How Python can be used to simulate a MapReduce Engine.
