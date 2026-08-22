# from pyexpat import model
from datasetgen import datasetgen

class perceptron:
    

    def __init__(self, input_size):
        self.weights = [0.0] * input_size
        self.bestWeights = []
        self.bestaccuracy = 0.0
        self.bestBias = 0.0
        self.train_count = 0
        self.bias = 0.0

    def bestPredict(self, inputs):
        summation = sum(w * i for w, i in zip(self.bestWeights, inputs)) + self.bestBias
        return 1 if summation > 0 else 0
    
    def get_weights(self):
        return self.weights

    def get_bias(self):
        return self.bias

    def predict(self, inputs):
        summation = sum(w * i for w, i in zip(self.weights, inputs)) + self.bias
        return 1 if summation > 0 else 0

    # def get_error(self, inputs, expected_output):
    
    def train(self, training_dataset):

        self.train_count += 1
        print(f"Training iteration: {self.train_count}")
                
        neterror=0
        for input, actual_output in training_dataset:

            predicted_output = self.predict(input)
            error = actual_output - predicted_output
            neterror += 1 if error != 0 else 0

            for i in range(len(self.weights)):
                self.weights[i] += error * input[i]

            self.bias += error

            print(f"Updated weights: {self.weights}, Bias: {self.bias}, Error: {error}, Input: {input}, Predicted Output: {predicted_output}, Actual Output: {actual_output}")

        accuracy = 1 - neterror/len(training_dataset)
        print(f"average accuracy: {accuracy}")

        if accuracy > self.bestaccuracy:
            self.bestaccuracy = accuracy
            self.bestWeights = self.weights[:]
            self.bestBias = self.bias
            
        if neterror > 0:
            self.train(training_dataset)


if __name__ == "__main__":
    n=int(input("Enter the number of inputs for AND operation (2 or more): "))

    model = perceptron(input_size=n)


    dataset=datasetgen()
    dataset.and_dataset(n)
    model.train(dataset.train_dataset)




    for input, _ in dataset:
        print(f"Input: {input}, Predicted Output: {model.bestPredict(input)}")
    print("\n\nTesting with the trained model:")
    for input, _ in dataset:
        print(f"Input: {input}, Predicted Output: {model.predict(input)}")

    print("\n\nTesting with the best model:")
    for input, _ in dataset.test_dataset:
        print(f"Input: {input}, Predicted Output: {model.bestPredict(input)}")
    print("\n\nFinal weights:", model.get_weights())
    print("Final bias:", model.get_bias())
    print("Best accuracy:", model.bestaccuracy)
    print("Best weights:", model.bestWeights)
    print("Best bias:", model.bestBias)