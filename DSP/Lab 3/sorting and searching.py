class ListADT:
	def __init__(self):
		self.arr = []

	def binarySearch(self, arr, low, high, target):
		if low > high:
			return - 1

		mid = (low + high) // 2

		if arr[mid] == target:
			return mid
		elif arr[mid] > target:
			return self.binarySearch(arr, low, mid - 1, target)
		else:
			return self.binarySearch(arr, mid + 1, high, target)

	def bubbleSort(self, arr):
		for i in range(1, len(arr) - 1):
			for j in range(0, len(arr) - 1):
				if arr[j] > arr[j + 1]:
					arr[j], arr[j + 1] = arr[j + 1], arr[j]
		return arr

	def selectionSort(self, arr):
		for i in range(0, len(arr) - 1):
			min_index = i
			for j in range(i + 1, len(arr)):
				if arr[j] < arr[min_index]:
					min_index = j
			arr[i], arr[min_index] = arr[min_index], arr[i]
		return arr

a = ListADT()
arr = [64, 1, 79, 89, 99, 78, 37, 53, 19, 100]

while True:
	chc = int(input("1) Binary Search\n2) Bubble Sort\n3) Selection Sort\n>>> "))

	if chc == 1:
		print("The element was found at:",a.binarySearch(arr, 0, len(arr), 78))
		print(arr)

	elif chc == 2:
		print("Sorted array:", a.bubbleSort(arr))

	elif chc == 3:
		print("Sorted array:", a.selectionSort(arr))

	elif chc == 4:
		print("Exiting...")
		break

	else:
		print("Enter valid choice")