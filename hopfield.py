import numpy as np


class HopfieldNetwork:
    
    
    def __init__(self, n_neurons):
        self.N = n_neurons
        self.W = np.zeros((self.N, self.N), dtype=float)

    def train(self, patterns):
        """
        Regla de Hebb para entrenar la red Hopfield con los patrones proporcionados.
        """
        self.W.fill(0)
        
        for p in patterns:
            p = np.asarray(p)
            self.W += np.outer(p, p)
        
        self.W /= self.N
        
        np.fill_diagonal(self.W, 0)

    def energy(self, state):
        """
        Calcula la energía de un estado dado.
        """
        return -0.5 * state @ self.W @ state
    
    def overlap(self, state, pattern):
        return np.dot(state, pattern) / self.N
        
    
    def update_neuron(self, state, i, T=0.0):
        """
        Actualiza solamente la neurona i.
        """
        h = np.dot(self.W[i], state)
        
        if T <= 0:
            
            if h > 0:
                new = 1
            elif h < 0:
                new = -1
            else:
                new = state[i]
        else:
            p = 1.0 / (1.0 + np.exp(-2*h/T))
            
            new = 1 if np.random.rand() < p else -1
        changed = new != state[i]
        state[i] = new
        
        return changed
    
    def update_epoch(self, state, T=0.0):
        """
        Actualiza todas las neuronas en un solo paso.
        """
        changed = False
        
        for i in np.random.permutation(self.N):
            changed |= self.update_neuron(state, i, T)
            
        return changed
    
    
    def run_animation(self,
                      initial_state,
                      target_pattern=None,
                      max_epochs=30,
                      T=0):
        
        state = initial_state.copy()
        
        history = [state.copy()]
        energies = [self.energy(state)]
        overlaps = []
        
        for epoch in range(max_epochs):
            
            changed = False
            
            indices = np.random.permutation(self.N)
            
            for i in indices:
                if self.update_neuron(state, i, T):
                    
                    history.append(state.copy())
                    energies.append(self.energy(state))
                    
                    if target_pattern is not None:
                        overlaps.append(
                            self.overlap(state,target_pattern)
                        )
            """
            for i in indices:
                
                if self.update_neuron(state, i, T):
                    changed = True
                
                history.append(state.copy())
                energies.append(self.energy(state))
                
                if target_pattern is not None:
                    overlaps.append(
                        self.overlap(state, target_pattern)
                    )
            
            if not changed:
                break """
        
        return history, energies, overlaps



  