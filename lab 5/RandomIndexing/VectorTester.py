import os
import math
import nltk
import numpy as np
import os.path
import argparse
from collections import defaultdict
from sklearn.neighbors import NearestNeighbors


"""
This file is part of the computer assignments for the course DD2418 Language engineering at KTH.
"""
class VectorTester:

    # Mapping from words to IDs.
    word2id = defaultdict(lambda: None)

    # Mapping from IDs to words.
    id2word = defaultdict(lambda: None)

    # Dimension of word vectors (to be set when the vector file is read).
    dimension = 0

    # Mapping from word IDs to word vectors.
    vector = []
 
    # Neighbours
    nbrs = None

    
    def interact(self):
        text = input('> ')
        while text != 'exit':
            text = text.split()
            neighbors = self.find_nearest(text)
            for w, n in zip(text, neighbors):
                print("Neighbors for {}: {}".format(w, n))
            text = input('> ')

            
    def find_nearest(self, words, k=5, metric='cosine'):
        """
        Function returning k nearest neighbors with distances for each word
        in `words`
        
        We suggest using the nearest-neighbors implementation from scikit-learn.
        Carefully check the documentation regarding the parameters passed to
        the algorithm.
    
        Imagine you want to find 5 nearest neighbors for the words "harry"
        and "ron" using the "cosine" distance metric. Then you would need
        to call `self.find_nearest(["harry", "ron"], k=5, metric="cosine")`.

        The output of the function would then be the following list of lists
        of tuples (LLT) (all words and distances are just example values):
    
        [[('harry', 0.0), ('percy', 0.2), ('hagrid', 0.22), ('neville', 0.24),
          ('snape', 0.25)],
         [('ron', 0.0), ('hermione', 0.22), ('luna', 0.23), ('ginny', 0.25),
        ('tonks', 0.27)]]
        
        The i-th element of the list would correspond to the k nearest neighbors
        for the i-th word in the `words` input list. Each tuple contains a word
        and a distance. The tuples are sorted either by ascending distance.
        
        :param      words:   Words for the nearest neighbors to be found
        :type       words:   list
        :param      metric:  The similarity/distance metric
        :type       metric:  string
        """

        # REPLACE THE STATEMENT BELOW WITH YOUR CODE
        if self.nbrs is None or self.nbrs.metric != metric: # Bygger bara kNN en gång (i början) såvida inte metric ändras
            self.nbrs = NearestNeighbors(metric=metric)
            self.nbrs.fit(np.array(self.vector))            # Gör om listan till [len, dim]

        result = []
        for word in words:
            word_id = self.word2id[word.lower()]
            # Tomt resultat om okänt ord
            if word_id is None:
                result.append([])
                continue
            distances, indices = self.nbrs.kneighbors([self.vector[word_id]], n_neighbors=k)    # Sparar k=5 avstånd och id:n
            
            # Sparar de k=5 närmsta grannarna och deras avstånd, sorterat från närmast
            neighbors = []
            for d, i in zip(distances[0], indices[0]):
                neighbors.append((self.id2word[i], round(float(d), 3)))
            result.append(neighbors)
        return result


    # Reads the vectors from file
    def read_vectors(self, fname):
        i = 0
        with open(fname, 'r', encoding='utf-8') as f:
            for line in f:
                data = line.split()
                w = data[0]
                vec = np.array([float(x) for x in data[1:]])
                self.id2word[i] = w
                self.word2id[w] = i
                self.vector.append(vec)
                i += 1
        f.close()
        self.dimension = len( self.vector[0] )

       
def main() :
    os.environ['OMP_NUM_THREADS'] = '1'
    # Parse command line arguments
    parser = argparse.ArgumentParser(description='Vector tester')
    parser.add_argument('--file', '-f', type=str,  required=True, help='The files used in the training.')

    arguments = parser.parse_args()  

    vt = VectorTester()
    vt.read_vectors( arguments.file )
    vt.interact()


        
if __name__ == '__main__' :
    main()    

