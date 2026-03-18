import pennylane as qml
from pennylane import numpy as np

class Deutsch:
    def __init__(self):
        self.qubits = 2
        self.functions = [self.constant_0_function, 
                          self.constant_1_function, 
                          self.identity_function, 
                          self.not_function]
        #######################
        ### YOUR CODE BELOW ###
        #######################
        # Inialize the number of qubits. Use the lightning.qubit device for faster simulation
        self.dev = qml.device("lightning.qubit", wires=self.qubits, shots=1)
    
    def constant_0_function(self,x:int):
        """ Implement a constant function. The function should return 0 for all inputs.

        Args:
            x (int): Function input. Either 0 or 1.
        """
        return 0
    
    def constant_1_function(self,x:int):
        """ Implement a constant function. The function should return 1 for all inputs.
        Args:
            x (int): Function input. Either 0 or 1.
        """
        return 1

    def identity_function(self,x:int):
        """ Implement an identity function (or balanced). The function should return the input value.

        Args:
            x (int): Function input. Either 0 or 1.
        """
        return x

    def not_function(self,x:int):
        """ Implement a NOT function (or balanced). The function should return the negation of the input value.

        Args:
            x (int): Function input. Either 0 or 1.
        """
        return 1 - x
    
    def create_oracle_unitary(self,g)-> qml.QNode:
        """ Create a unitary matrix that implements the oracle for the function g. 
        It takes a state x \otimes y  -> x \otimes (y XOR g(x)).

        Args:
            g (function): The function being tested. It should be of hte 
        """
        assert g in  self.functions, "Function not in the list of functions"
        U_gen = np.zeros((4, 4)) # Create a matrix of zeroes with the shape of the desired unitary
        idx= 0
        for x in range(2):
            for y in range(2):
                val = y ^ g(x) # Compute the XOR of Y and g(x)
                ## Remember as our final state is x \otimes val, we have to convert val to the row correct index for col idx
                # The column index corresponds to input state |x, y> which is integer 2*x + y
                # The row index corresponds to output state |x, val> which is integer 2*x + val
                row = 2 * x + val
                
                # Set the value of the unitary matrix at (val,idx) to 1
                U_gen[row, idx] = 1
                
                idx+=1 # Do not modify this line
                
        return U_gen # Return the unitary matrix
    
    def deutsch_circuit(self,U:np.array) -> qml.QNode :
        """ Create the Deutsch circuit using the unitary U.

        Args:
            U (np.array): Unitary that implements the function to be tested

        Returns:
            qml.QNode: The quantum circuit for Deutsch's algorithm given a unitary U
        """

        # Create a Qnode decorator with the device
        @qml.qnode(self.dev)
        def circuit():
            # Apply the appropriate gates to create the Deutsch circuit
            
            # Prepare state |-> on qubit 1 (ancilla)
            qml.PauliX(wires=1)
            
            # Apply Hadamard to both qubits to create superposition
            qml.Hadamard(wires=0)
            qml.Hadamard(wires=1)
            
            # Apply Oracle Unitary
            qml.QubitUnitary(U, wires=[0, 1])
            
            # Apply Hadamard to the first qubit (input register)
            qml.Hadamard(wires=0)

            # Measure the first qubit
            return qml.sample(wires=0)
        return circuit
    
    def run(self):
        """Run the Deutsch algorithm for all functions and return the results"""
        # raise NotImplementedError # Remove this line when you implement the function
        results = {}
        for f in self.functions:
            U = self.create_oracle_unitary(f) # Get the Unitary for the function f
            circuit = self.deutsch_circuit(U) # Get the Qnode for the circuit
            result = circuit() # Get the result |0> or |1> as an int
            ###########################
            ### Do not Modify Below ###
            ###########################
            if result == 0:
                out = "Constant Function"
            else:
                out = "Balanced Function"
            
            results[f.__name__] = out
        return results