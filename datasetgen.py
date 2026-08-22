import random
class datasetgen:
    def __init__(self):
        self.dataset = []
        self.train_dataset = []
        self.test_dataset = []

    def and_dataset(self, n):
        dataset = []
        for i in range(2**n):
            input_values = [int(x) for x in format(i, f'0{n}b')]  # Generate binary representation
            output_value = all(input_values)  # Using logical AND for output
            dataset.append((input_values, output_value))
        self.dataset = dataset
        self.split_dataset(dataset)

    def or_dataset(self, n):
            dataset = []
            for i in range(2**n):
                input_values = [int(x) for x in format(i, f'0{n}b')]  # Generate binary representation
                output_value = any(input_values)  # Using logical OR for output
                dataset.append((input_values, output_value))
            self.dataset = dataset
            self.split_dataset(dataset)

    def xor_dataset(self, n):
        dataset = []
        for i in range(2**n):
            input_values = [int(x) for x in format(i, f'0{n}b')]  # Generate binary representation
            output_value = i % 2  # Using logical XOR for output
            dataset.append((input_values, output_value))
        self.dataset = dataset
        self.split_dataset(dataset)

    # inheritely put the only true and or only false or dample in training
    def split_dataset(self, dataset):
        temp=dataset[:-2]
        random.shuffle(temp)
        self.train_dataset = temp[:int(len(temp)*0.8)]+dataset[-2:]
        self.test_dataset = temp[int(len(temp)*0.8):]
        
