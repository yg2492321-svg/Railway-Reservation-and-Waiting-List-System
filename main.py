
# Railway Reservation & Waiting List System
# Data Structures: Queue, Circular Queue, Linked List

MAX_SEATS = 5
MAX_WAITING = 5


# Node for Linked List
class Passenger:
    def __init__(self, pid, name):
        self.pid = pid
        self.name = name
        self.next = None


# Linked List for confirmed passengers
class ConfirmedList:
    def __init__(self):
        self.head = None
        self.count = 0

    def add(self, pid, name):
        new_node = Passenger(pid, name)

        if self.head is None:
            self.head = new_node
        else:
            temp = self.head
            while temp.next:
                temp = temp.next
            temp.next = new_node

        self.count += 1

    def remove(self, pid):
        temp = self.head
        previous = None

        while temp:
            if temp.pid == pid:
                if previous is None:
                    self.head = temp.next
                else:
                    previous.next = temp.next

                self.count -= 1
                return temp.name

            previous = temp
            temp = temp.next

        return None

    def display(self):
        print("\n--- CONFIRMED PASSENGERS ---")
        temp = self.head

        if temp is None:
            print("No confirmed passengers.")
            return

        while temp:
            print(f"ID: {temp.pid} | Name: {temp.name}")
            temp = temp.next

    def search(self, pid):
        temp = self.head

        while temp:
            if temp.pid == pid:
                return temp.name
            temp = temp.next

        return None


# Circular Queue for waiting list
class CircularQueue:
    def __init__(self, capacity):
        self.capacity = capacity
        self.queue = [None] * capacity
        self.front = -1
        self.rear = -1
        self.count = 0

    def is_empty(self):
        return self.front == -1

    def is_full(self):
        return self.count == self.capacity

    def enqueue(self, passenger):
        if self.is_full():
            return False

        if self.is_empty():
            self.front = 0

        self.rear = (self.rear + 1) % self.capacity
        self.queue[self.rear] = passenger
        self.count += 1
        return True

    def dequeue(self):
        if self.is_empty():
            return None

        passenger = self.queue[self.front]
        self.queue[self.front] = None

        if self.front == self.rear:
            self.front = self.rear = -1
        else:
            self.front = (self.front + 1) % self.capacity

        self.count -= 1
        return passenger

    def search(self, pid):
        if self.is_empty():
            return None

        index = self.front

        for _ in range(self.count):
            passenger = self.queue[index]

            if passenger["id"] == pid:
                return passenger["name"]

            index = (index + 1) % self.capacity

        return None

    def display(self):
        print("\n--- WAITING LIST ---")

        if self.is_empty():
            print("No waiting passengers.")
            return

        index = self.front

        for _ in range(self.count):
            passenger = self.queue[index]
            print(
                f"ID: {passenger['id']} | "
                f"Name: {passenger['name']}"
            )
            index = (index + 1) % self.capacity


# Railway Reservation System
class RailwaySystem:
    def __init__(self):
        self.confirmed = ConfirmedList()
        self.waiting = CircularQueue(MAX_WAITING)
        self.next_id = 101

    def book_ticket(self):
        name = input("Enter Passenger Name: ").strip()

        if not name:
            print("Name cannot be empty!")
            return

        pid = self.next_id
        self.next_id += 1

        if self.confirmed.count < MAX_SEATS:
            self.confirmed.add(pid, name)
            print("\nTicket Confirmed!")
            print("Passenger ID:", pid)

        else:
            passenger = {"id": pid, "name": name}

            if self.waiting.enqueue(passenger):
                print("\nPassenger added to Waiting List!")
                print("Passenger ID:", pid)
            else:
                print("\nWaiting List is Full!")
                print("No booking created.")

    def cancel_ticket(self):
        try:
            pid = int(input("Enter Passenger ID to Cancel: "))
        except ValueError:
            print("Please enter a valid ID.")
            return

        name = self.confirmed.remove(pid)

        if name is None:
            print("Confirmed passenger ID not found!")
            return

        print(f"\nTicket of {name} cancelled successfully!")

        # Automatically confirm first waiting passenger
        if not self.waiting.is_empty():
            passenger = self.waiting.dequeue()

            self.confirmed.add(
                passenger["id"],
                passenger["name"]
            )

            print("\nWaiting Passenger Confirmed!")
            print("ID:", passenger["id"])
            print("Name:", passenger["name"])

    def search_passenger(self):
        try:
            pid = int(input("Enter Passenger ID: "))
        except ValueError:
            print("Please enter a valid ID.")
            return

        name = self.confirmed.search(pid)

        if name:
            print("Passenger Found in Confirmed List!")
            print("ID:", pid, "| Name:", name)
            return

        name = self.waiting.search(pid)

        if name:
            print("Passenger Found in Waiting List!")
            print("ID:", pid, "| Name:", name)
        else:
            print("Passenger Not Found!")

    def menu(self):
        while True:
            print("\n================================")
            print(" RAILWAY RESERVATION SYSTEM")
            print("================================")
            print("1. Book Ticket")
            print("2. Cancel Ticket")
            print("3. Display Confirmed Passengers")
            print("4. Display Waiting List")
            print("5. Search Passenger")
            print("6. Exit")

            choice = input("\nEnter Your Choice: ").strip()

            if choice == "1":
                self.book_ticket()

            elif choice == "2":
                self.cancel_ticket()

            elif choice == "3":
                self.confirmed.display()

            elif choice == "4":
                self.waiting.display()

            elif choice == "5":
                self.search_passenger()

            elif choice == "6":
                print("\nThank You for Using Railway System!")
                break

            else:
                print("Invalid Choice! Try Again.")


# Main Program
if __name__ == "__main__":
    railway = RailwaySystem()
    railway.menu()
