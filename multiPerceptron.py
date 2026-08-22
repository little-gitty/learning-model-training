
from perceptron import perceptron


class multiPerceptron:
    perceptrons = []

    def __init__(self, input_size, perceptron_count):
        self.perceptrons = [perceptron(input_size) for _ in range(perceptron_count)]
        self.result=perceptron(perceptron_count)

    def get_weights(self):
        return [p.get_weights() for p in self.perceptrons]

    def get_bias(self):
        return [p.get_bias() for p in self.perceptrons]

    def predict(self, inputs):
        layer=[p.predict(inputs) for p in self.perceptrons]
        return self.result.predict(layer) 

    def train(self, training_dataset):
        for inputs, expected_output in training_dataset:
            layer=[p.predict(inputs) for p in self.perceptrons]
            self.result.train([layer, expected_output])
            for p in self.perceptrons:
                p.train([inputs, expected_output])

if __name__ == "__main__":
    mp = multiPerceptron(2, 3)
    training_data = [
        ([0, 0], 0),
        ([0, 1], 1),
        ([1, 0], 1),
        ([1, 1], 0)
    ]

    print(mp.predict([0, 0]))  # Expected output: close to 0
    print(mp.predict([0, 1]))  # Expected output: close to 1
    print(mp.predict([1, 0]))  # Expected output: close to 1
    print(mp.predict([1, 1]))  # Expected output: close to 0