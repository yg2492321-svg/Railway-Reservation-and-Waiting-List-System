# 🚆 Railway Reservation & Waiting List System

## 📌 Project Overview
The **Railway Reservation & Waiting List System** is a Python-based console application developed to manage railway ticket bookings, cancellations, confirmed passengers, and waiting lists.

This project uses three important Data Structures:
- **Queue**
- **Circular Queue**
- **Linked List**

The system automatically confirms the ticket of the first waiting passenger whenever a confirmed passenger cancels their ticket.

## 🎯 Objectives
- To manage railway ticket reservations.
- To maintain a list of confirmed passengers.
- To manage waiting passengers using a Circular Queue.
- To automatically confirm waiting passengers when seats become available.
- To search passenger details using Passenger ID.
- To understand the practical implementation of Data Structures.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Programming Language |
| Linked List | Store confirmed passengers |
| Circular Queue | Manage waiting passengers |
| Queue | Maintain FIFO booking order |
| VS Code / PyCharm | Code Editor |

## ⚙️ Main Features

1. **Book Ticket:** Books a ticket if a seat is available.
2. **Waiting List:** Adds passengers to the waiting list when all confirmed seats are occupied.
3. **Cancel Ticket:** Cancels an existing confirmed ticket.
4. **Automatic Confirmation:** Confirms the first waiting passenger when a confirmed ticket is cancelled.
5. **Display Confirmed Passengers:** Shows all confirmed passengers.
6. **Display Waiting List:** Displays passengers waiting for confirmation.
7. **Search Passenger:** Finds a passenger using their ID.

## 📊 Data Structures Used

### 1. Linked List
A Linked List is used to store confirmed passengers. Each node contains:
- Passenger ID
- Passenger Name
- Address of the next node

### 2. Circular Queue
A Circular Queue is used to manage the waiting list. It follows the FIFO (First In, First Out) principle.

### 3. Queue
The FIFO concept ensures that the passenger who joined the waiting list first gets the available seat first.

## 🔢 System Configuration

- Maximum Confirmed Seats: **5**
- Maximum Waiting List: **5**
- Starting Passenger ID: **101**

## 💻 Installation & Execution

### Step 1: Install Python
Download and install Python from:
https://www.python.org/downloads/

### Step 2: Create Project File
Save your Python code in a file named:

`railway_reservation.py`

### Step 3: Open Terminal
Navigate to your project folder.

### Step 4: Run the Program

```bash
python railway_reservation.py
```

## 📋 Main Menu

```text
================================
 RAILWAY RESERVATION SYSTEM
================================
1. Book Ticket
2. Cancel Ticket
3. Display Confirmed Passengers
4. Display Waiting List
5. Search Passenger
6. Exit

Enter Your Choice:
```

## 🧪 Example Working

Suppose five passengers book tickets:

- Passenger 101 – Confirmed
- Passenger 102 – Confirmed
- Passenger 103 – Confirmed
- Passenger 104 – Confirmed
- Passenger 105 – Confirmed

The sixth passenger (ID 106) joins the waiting list.

When passenger 102 cancels their ticket, passenger 106 automatically gets a confirmed ticket.

## ⏱️ Time Complexity

| Operation | Time Complexity |
|---|---|
| Book Confirmed Ticket | O(n) |
| Cancel Ticket | O(n) |
| Search Passenger | O(n) |
| Display Passengers | O(n) |
| Waiting List Enqueue | O(1) |
| Waiting List Dequeue | O(1) |

## 🚀 Future Enhancements
- Graphical User Interface (GUI).
- Database connectivity.
- Train selection and seat numbers.
- Passenger login and registration.
- Ticket receipt generation.
- Date-wise train reservations.

## 🎓 Project Information

**Project Name:** Railway Reservation & Waiting List System

**Programming Language:** Python

**Subject:** Data Structures and Algorithms (DSA)

**Data Structures:** Queue, Circular Queue, Linked List

**Project Level:** B.Tech – 2nd Year

## 👨‍💻 Conclusion

This project demonstrates the practical application of Data Structures in a railway reservation system. It helps understand how Linked Lists and Circular Queues can be used to manage confirmed bookings and waiting lists efficiently.

