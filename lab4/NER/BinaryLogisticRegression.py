from __future__ import print_function
import math
import random
import numpy as np
import matplotlib.pyplot as plt

"""
This file is part of the computer assignments for the course DD1418 at KTH.
"""

class BinaryLogisticRegression(object):
    """
    This class performs binary logistic regression using batch gradient descent
    or stochastic gradient descent
    """

    #  ------------- Hyperparameters ------------------ #

    LEARNING_RATE = 0.01  # The learning rate.
    CONVERGENCE_MARGIN = 0.001  # The convergence criterion.
    MAX_ITERATIONS = 100 # Maximal number of passes through the datapoints in stochastic gradient descent.
    MINIBATCH_SIZE = 1000 # Minibatch size (only for minibatch gradient descent)

    # ----------------------------------------------------------------------


    def __init__(self, x=None, y=None, theta=None):
        """
        Constructor. Imports the data and labels needed to build theta.

        @param x The input as a DATAPOINT*FEATURES array.
        @param y The labels as a DATAPOINT array.
        @param theta A ready-made model. (instead of x and y)
        """
        if not any([x, y, theta]) or all([x, y, theta]):
            raise Exception('You have to either give x and y or theta')

        if theta:
            self.FEATURES = len(theta)
            self.theta = theta

        elif x and y:
            # Number of datapoints.
            self.DATAPOINTS = len(x)

            # Number of features.
            self.FEATURES = len(x[0]) + 1

            # Encoding of the data points (as a DATAPOINTS x FEATURES size array).
            self.x = np.concatenate((np.ones((self.DATAPOINTS, 1)), np.array(x)), axis=1)

            # Correct labels for the datapoints.
            self.y = np.array(y)

            # The weights we want to learn in the training phase.
            self.theta = np.random.uniform(-1, 1, self.FEATURES)

            # The current gradient.
            self.gradient = np.zeros(self.FEATURES)



    # ----------------------------------------------------------------------


    def loss(self, x, y):
        """
        Computes the loss function given the input features x and labels y

        :param      x:    The input features
        :param      y:    The correct labels
        """
        # Räkna ut P(y=1|x) = σ(θᵀx) för alla datapunkter på en gång (matris gånger vektor).
        p = self.sigmoid(x.dot(self.theta))
        # Ett litet tal som skydd så att vi aldrig tar log(0), vilket ger -oändligheten.
        eps = 1e-12
        # Klipp sannolikheterna till intervallet [eps, 1-eps] av samma anledning.
        p = np.clip(p, eps, 1 - eps)
        # Korsentropi-förlust: medelvärdet av -[y·log(p) + (1-y)·log(1-p)] över alla datapunkter.
        return -np.mean(y * np.log(p) + (1 - y) * np.log(1 - p))


    def sigmoid(self, z):
        """
        The logistic function.
        """
        return 1.0 / ( 1 + np.exp(-z) )


    def conditional_prob(self, label, datapoint):
        """
        Computes the conditional probability P(label|datapoint)
        """
       # Linjär poäng z = θᵀx för den valda datap unkten, omvandlad till P(etikett=1|x) med sigmoid.
        prob_one = self.sigmoid(self.x[datapoint].dot(self.theta))
        # Om vi frågar efter etikett 1 returnerar vi σ(θᵀx), annars 1 - σ(θᵀx).
        return prob_one if label == 1 else 1 - prob_one


    def compute_gradient_for_all(self):
        """
        Computes the gradient based on the entire dataset
        (used for batch gradient descent).
        """
        # Modellens förutsägelser σ(θᵀx) för alla datapunkter, som en vektor av längd DATAPOINTS.
        predictions = self.sigmoid(self.x.dot(self.theta))
        # Felet för varje datapunkt: förutsägelse minus korrekt etikett, dvs (σ(θᵀx) - y).
        error = predictions - self.y
        # gradient[k] = (1/m) Σ x_k·fel. xᵀ·fel räknar ut summan för alla k samtidigt, sen delar vi med m.
        self.gradient = self.x.T.dot(error) / self.DATAPOINTS


    def compute_gradient_minibatch(self, minibatch):
        """
        Computes the gradient based on a minibatch
        (used for minibatch gradient descent).
        """
        # Plocka ut raderna (datapunkterna) som ingår i minibatchen; minibatch är en lista med index.
        x_batch = self.x[minibatch]
        # Plocka ut de korrekta etiketterna för samma datapunkter.
        y_batch = self.y[minibatch]
        # Förutsägelserna σ(θᵀx) för datapunkterna i minibatchen.
        predictions = self.sigmoid(x_batch.dot(self.theta))
        # Samma formel som för hela datamängden, men medelvärdet tas bara över minibatchen.
        self.gradient = x_batch.T.dot(predictions - y_batch) / len(minibatch)


    def compute_gradient(self, datapoint):
        """
        Computes the gradient based on a single datapoint
        (used for stochastic gradient descent).
        """
        # Särdragsvektorn för den enda datapunkten (inklusive dummy-särdraget 1).
        x_i = self.x[datapoint]
        # Felet för datapunkten: σ(θᵀx) - y (ett enda tal).
        error = self.sigmoid(x_i.dot(self.theta)) - self.y[datapoint]
        # gradient[k] = x_k·fel för varje k; ingen medelvärdesbildning eftersom det bara är en punkt.
        self.gradient = x_i * error


    def stochastic_fit(self):
        """
        Performs Stochastic Gradient Descent.
        """
        self.init_plot(self.FEATURES)

        # Kör högst MAX_ITERATIONS varv (epoker); varje varv består av DATAPOINTS slumpmässiga steg.
        for epoch in range(self.MAX_ITERATIONS):
            # Ett varv: lika många uppdateringar som det finns datapunkter.
            for _ in range(self.DATAPOINTS):
                # Välj en slumpmässig datapunkt i, 0 <= i < m.
                i = random.randrange(self.DATAPOINTS)
                # Räkna ut gradienten baserat på bara den datapunkten.
                self.compute_gradient(i)
                # Uppdatera alla vikter samtidigt: θ = θ - α·gradient.
                self.theta -= self.LEARNING_RATE * self.gradient

            # Plotta förlusten efter varje varv (avkommentera för att följa konvergensen, men det blir långsammare).
            # self.update_plot(self.loss(self.x, self.y))

            # Räkna ut den riktiga gradienten över hela datamängden för att kontrollera konvergens.
            self.compute_gradient_for_all()
            # Skriv ut hur långt vi har kommit, så man ser att något händer.
            print('Epoch {}: sum of squared gradient = {:.6f}'.format(epoch + 1, np.sum(self.gradient ** 2)))
            # Om summan av kvadraterna av gradienten är tillräckligt liten har vi konvergerat och avbryter.
            if np.sum(self.gradient ** 2) < self.CONVERGENCE_MARGIN:
                break


    def minibatch_fit(self):
        """
        Performs Mini-batch Gradient Descent.
        """
        self.init_plot(self.FEATURES)

        # Kör högst MAX_ITERATIONS varv (epoker) genom datamängden.
        for epoch in range(self.MAX_ITERATIONS):
            # Blanda ordningen på alla datapunkters index så att minibatcharna blir slumpmässiga.
            indices = np.random.permutation(self.DATAPOINTS)
            # Gå igenom de blandade indexen i bitar om MINIBATCH_SIZE stycken.
            for start in range(0, self.DATAPOINTS, self.MINIBATCH_SIZE):
                # Indexen som ingår i den här minibatchen (den sista kan vara mindre).
                minibatch = indices[start:start + self.MINIBATCH_SIZE]
                # Räkna ut gradienten som medelvärde över minibatchen.
                self.compute_gradient_minibatch(minibatch)
                # Uppdatera alla vikter samtidigt: θ = θ - α·gradient.
                self.theta -= self.LEARNING_RATE * self.gradient

            # Plotta förlusten efter varje varv (avkommentera för att följa konvergensen).
            # self.update_plot(self.loss(self.x, self.y))

            # Räkna ut gradienten över hela datamängden för att kontrollera konvergens.
            self.compute_gradient_for_all()
            # Skriv ut framstegen efter varje varv.
            print('Epoch {}: sum of squared gradient = {:.6f}'.format(epoch + 1, np.sum(self.gradient ** 2)))
            # Avbryt när summan av kvadraterna av gradienten är under konvergensgränsen.
            if np.sum(self.gradient ** 2) < self.CONVERGENCE_MARGIN:
                break


    def fit(self):
        """
        Performs Batch Gradient Descent
        """
        self.init_plot(self.FEATURES)

        # Räknare för antalet iterationer, bara för att kunna skriva ut och plotta.
        iteration = 0
        # Upprepa tills konvergens.
        while True:
            # Räkna ut gradienten baserat på hela träningsmängden.
            self.compute_gradient_for_all()
            # Uppdatera alla vikter samtidigt: θ[k] = θ[k] - α·gradient[k] för alla k.
            self.theta -= self.LEARNING_RATE * self.gradient
            # Öka iterationsräknaren.
            iteration += 1

            # Plotta förlusten var 10:e iteration (avkommentera för att följa konvergensen; gör träningen långsammare).
            # if iteration % 10 == 0:
            #     self.update_plot(self.loss(self.x, self.y))

            # Konvergens: summan av kvadraterna av de partiella derivatorna är mindre än marginalen.
            if np.sum(self.gradient ** 2) < self.CONVERGENCE_MARGIN:
                break

        # Skriv ut hur många iterationer som behövdes.
        print('Converged after {} iterations'.format(iteration))


    def classify_datapoints(self, test_data, test_labels):
        """
        Classifies datapoints
        """
        print('Model parameters:');

        print('  '.join('{:d}: {:.4f}'.format(k, self.theta[k]) for k in range(self.FEATURES)))

        self.DATAPOINTS = len(test_data)

        self.x = np.concatenate((np.ones((self.DATAPOINTS, 1)), np.array(test_data)), axis=1)
        self.y = np.array(test_labels)
        confusion = np.zeros((self.FEATURES, self.FEATURES))

        for d in range(self.DATAPOINTS):
            prob = self.conditional_prob(1, d)
            predicted = 1 if prob > .5 else 0
            confusion[predicted][self.y[d]] += 1

        print('                       Real class')
        print('                 ', end='')
        print(' '.join('{:>8d}'.format(i) for i in range(2)))
        for i in range(2):
            if i == 0:
                print('Predicted class: {:2d} '.format(i), end='')
            else:
                print('                 {:2d} '.format(i), end='')
            print(' '.join('{:>8.3f}'.format(confusion[i][j]) for j in range(2)))

        # --- Uppgift 5: accuracy, precision och recall ---
        # Förväxlingsmatrisen är indexerad som confusion[förutsagd][verklig].
        # Sanna negativa: förutsagt "inte namn" och var "inte namn".
        tn = confusion[0][0]
        # Falska negativa: förutsagt "inte namn" men var egentligen "namn".
        fn = confusion[0][1]
        # Falska positiva: förutsagt "namn" men var egentligen "inte namn".
        fp = confusion[1][0]
        # Sanna positiva: förutsagt "namn" och var "namn".
        tp = confusion[1][1]
        # Accuracy: andelen korrekta förutsägelser av alla förutsägelser.
        accuracy = (tp + tn) / (tp + tn + fp + fn)
        # Precision för "name": av allt modellen kallade namn, hur stor andel var verkligen namn. (max(...,1) skyddar mot division med 0)
        precision_name = tp / max(tp + fp, 1)
        # Recall för "name": av alla verkliga namn, hur stor andel hittade modellen.
        recall_name = tp / max(tp + fn, 1)
        # Precision för "no name": av allt modellen kallade icke-namn, hur stor andel var verkligen icke-namn.
        precision_noname = tn / max(tn + fn, 1)
        # Recall för "no name": av alla verkliga icke-namn, hur stor andel klassades rätt.
        recall_noname = tn / max(tn + fp, 1)
        # Skriv ut resultaten.
        print('Accuracy:              {:.4f}'.format(accuracy))
        print('Precision (name):      {:.4f}'.format(precision_name))
        print('Recall    (name):      {:.4f}'.format(recall_name))
        print('Precision (no name):   {:.4f}'.format(precision_noname))
        print('Recall    (no name):   {:.4f}'.format(recall_noname))


    def print_result(self):
        print(' '.join(['{:.2f}'.format(x) for x in self.theta]))
        print(' '.join(['{:.2f}'.format(x) for x in self.gradient]))


    # ----------------------------------------------------------------------

    def update_plot(self, *args):
        """
        Handles the plotting
        """
        if self.i == []:
            self.i = [0]
        else:
            self.i.append(self.i[-1] + 1)

        for index, val in enumerate(args):
            self.val[index].append(val)
            self.lines[index].set_xdata(self.i)
            self.lines[index].set_ydata(self.val[index])

        self.axes.set_xlim(0, 1+max(self.i) * 1.5)
        self.axes.set_ylim(0, max(max(self.val)) * 1.5)

        plt.draw()
        plt.pause(1e-20)


    def init_plot(self, num_axes):
        """
        num_axes is the number of variables that should be plotted.
        """
        self.i = []
        self.val = []
        plt.ion()
        self.axes = plt.gca()
        self.lines =[]

        for i in range(num_axes):
            self.val.append([])
            self.lines.append([])
            self.lines[i], = self.axes.plot([], self.val[0], '-', c=[random.random() for _ in range(3)], linewidth=1.5, markersize=4)

    # ----------------------------------------------------------------------


def main():
    """
    Tests the code on a toy example.
    """
    x = [
        [ 1,1 ], [ 0,0 ], [ 1,0 ], [ 0,0 ], [ 0,0 ], [ 0,0 ],
        [ 0,0 ], [ 0,0 ], [ 1,1 ], [ 0,0 ], [ 0,0 ], [ 1,0 ],
        [ 1,0 ], [ 0,0 ], [ 1,1 ], [ 0,0 ], [ 1,0 ], [ 0,0 ]
    ]

    #  Encoding of the correct classes for the training material
    y = [1, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 0, 0, 0, 1, 0]
    b = BinaryLogisticRegression(x, y)
    b.fit()
    b.print_result()


if __name__ == '__main__':
    main()
