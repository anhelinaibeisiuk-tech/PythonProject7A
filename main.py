

class Node:
  

    def __init__(self, data):
        self.data = data
        self.next = None


class LinkedQueue:


    def __init__(self):
        self.head = None  # Вказівник на початок черги
        self.tail = None  # Вказівник на кінець черги
        self._count = 0  # Лічильник кількості елементів

    def enqueue(self, item):
   
        new_node = Node(item)
        if self.tail is None:
            self.head = new_node
            self.tail = new_node
        else:
            self.tail.next = new_node
            self.tail = new_node
        self._count += 1

    def dequeue(self):
      
        if self.head is None:
            print("Помилка: Черга порожня!")
            return None

        removed_data = self.head.data
        self.head = self.head.next

        if self.head is None:
            self.tail = None

        self._count -= 1
        return removed_data

    def size(self):
       
        return self._count

    def display(self):
       
        if self.head is None:
            print("Черга порожня.")
            return

        current = self.head
        elements = []
        while current:
            elements.append(str(current.data))
            current = current.next
        print("Черга (Head -> Tail): " + " -> ".join(elements))




class ArrayQueue:
  

    def __init__(self, capacity=13):
        self.capacity = capacity
        self.array = [None] * capacity
        self.head = 0  # Індекс початку черги
        self.tail = 0  # Індекс кінця черги
        self._count = 0

    def enqueue(self, item):
       
        if self._count == self.capacity:
            print("Помилка: Переповнення черги!")
            return False

        self.array[self.tail] = item
        self.tail = (self.tail + 1) % self.capacity
        self._count += 1
        return True

    def dequeue(self):
       
        if self._count == 0:
            print("Помилка: Черга порожня!")
            return None

        removed_data = self.array[self.head]
        self.array[self.head] = None
        self.head = (self.head + 1) % self.capacity
        self._count -= 1
        return removed_data

    def size(self):
      
        return self._count

    def display(self):
    
        if self._count == 0:
            print("Черга порожня.")
            return

        elements = []
        idx = self.head
        for _ in range(self._count):
            elements.append(str(self.array[idx]))
            idx = (idx + 1) % self.capacity
        print("Черга (Масив): [" + ", ".join(elements) + "]")




if __name__ == "__main__":
    print("--- 1. ТЕСТУВАННЯ ЧЕРГИ НА ВУЗЛАХ (ПОСИЛАННЯХ) ---")
    queue_linked = LinkedQueue()

   
    queue_linked.enqueue(6)
    queue_linked.enqueue(4)
    queue_linked.enqueue(6)
    queue_linked.enqueue(2)
    queue_linked.enqueue(7)

    queue_linked.display()
    print("Кількість елементів у черзі:", queue_linked.size())

    print("Видалено з черги:", queue_linked.dequeue())
    print("Видалено з черги:", queue_linked.dequeue())

    queue_linked.display()
    print("Поточна кількість елементів:", queue_linked.size())

    print("\n--- 2. ТЕСТУВАННЯ ЧЕРГИ НА МАСИВІ ---")
    queue_array = ArrayQueue(capacity=13)

    queue_array.enqueue(6)
    queue_array.enqueue(4)
    queue_array.enqueue(6)
    queue_array.enqueue(2)
    queue_array.enqueue(7)

    queue_array.display()
    print("Кількість елементів у черзі:", queue_array.size())

    print("Видалено з черги:", queue_array.dequeue())
    queue_array.display()
    print("Поточна кількість елементів:", queue_array.size())
