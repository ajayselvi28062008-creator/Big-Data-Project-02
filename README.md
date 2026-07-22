# 🏆 MapReduce Engine using Python - Sports Data Analysis

## 📌 Project Overview

This project demonstrates the implementation of a simple **MapReduce Engine** using Python. The input dataset contains different sports names, and the MapReduce process counts the occurrence of each sport using the Mapper, Partitioner, and Reducer stages.

The project simulates the basic working of the Hadoop MapReduce framework on a small dataset.

---

## 🎯 Objective

The objective of this project is to understand the MapReduce programming model by processing sports data through different stages and generating the frequency of each sport.

---

## 🛠️ Technologies Used

- Python 3.x
- File Handling
- Hash Partitioning
- Dictionary
- Functions

---

## 📁 Project Structure

```
MapReduce/
│── input.txt
│── main.py
│── mapper.py
│── partitioner.py
│── reducer.py
```

---

## 📄 File Description

### 📌 main.py

Acts as the controller of the project.

Responsibilities:

- Reads the input file
- Splits the data into chunks
- Calls the Mapper
- Calls the Partitioner
- Calls the Reducer
- Displays the final output

---

### 📌 mapper.py

The Mapper reads each sport from the input file and converts it into an intermediate key-value pair.

Example:

Input

```
Cricket
```

Output

```
(Cricket, 1)
```

---

### 📌 partitioner.py

The Partitioner distributes the intermediate key-value pairs using the hash function.

```
hash(key) % number_of_reducers
```

This ensures that all identical sports are processed by the same reducer.

---

### 📌 reducer.py

The Reducer groups identical sports together and calculates their total count.

Example

```
Cricket 1
Cricket 1
Cricket 1
```

Output

```
Cricket 3
```

---

### 📌 input.txt

Contains sports names used as input for the MapReduce process.

Example

```
Cricket Football Cricket
Football Hockey Tennis
Kabaddi Cricket
```

---

## ▶️ Execution Steps

1. Open the project in Visual Studio Code.

2. Open the Terminal.

3. Run the following command:

```
python main.py
```

4. The program displays:

- Partition Output
- Final Frequency Count

---

## 📊 Sample Output

```
----- Final Output -----

Badminton 2
Cricket 8
Football 6
Hockey 4
Kabaddi 3
Tennis 4
Volleyball 2
```

---

## 🔄 MapReduce Workflow

```
          input.txt
               │
               ▼
          Read Input
               │
               ▼
            Mapper
               │
               ▼
         Key-Value Pairs
               │
               ▼
          Partitioner
               │
               ▼
        Group by Hash Key
               │
               ▼
            Reducer
               │
               ▼
          Final Output
```

---

## 📚 Concepts Used

- MapReduce
- Mapper
- Partitioner
- Reducer
- Hash Function
- Key-Value Pairs
- Data Aggregation
- File Handling in Python

---

## 🎓 Learning Outcomes

After completing this project, we learned:

- The working principle of MapReduce.
- How Mapper converts records into key-value pairs.
- How Hash Partitioning distributes data.
- How Reducer aggregates identical keys.
- How Python can be used to simulate a MapReduce Engine.

---

## 👨‍💻 Author

**Walsh Jeslin**

Bachelor of Computer Applications (BCA)

Kamaraj College
