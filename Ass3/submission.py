import numpy as np
import pennylane as qml

class PennyLaneIntro:
    def __init__(self):
        pass
    # ---------------- ----------------  Question 1 ---------------- ----------------  
    
    def circuit_1(self, theta:float, phi:float): # 3 points
        """ Generate a circuit based on Question 1.
        """
        qml.Hadamard(wires=0)
        qml.RX(theta, wires=2)
        qml.CNOT(wires=[0, 2])
        qml.CNOT(wires=[0, 1])
        qml.RY(phi, wires=1)


        return qml.probs(wires=[0, 1, 2])
    
    # ---------------- ----------------  Question 2 ---------------- ----------------  
    
    def create_qnode(self): # 3 points
        """ Return QNode and the output of the QNode """
        
        dev = qml.device("default.qubit", wires=3) 

        @qml.qnode(dev)
        def circuit_2(theta, phi, omega):
            """ Generate a circuit based on Question 2
            """
            qml.RX(theta, wires=0)
            qml.RY(phi, wires=1)
            qml.RY(omega, wires=2)
            qml.CNOT(wires=[0, 1])
            qml.CNOT(wires=[1, 2])
            qml.CNOT(wires=[2, 0])

            return qml.probs(wires=[0, 1, 2])
        
        theta, phi, omega = 0.1, 0.2, 0.3
        return circuit_2, circuit_2(theta, phi, omega)
    
    # ---------------- ----------------  Question 3 ---------------- ----------------  

    def applying_unitaries(self, U): # 3 points
        n_qubits = int(np.log2(U.shape[0]))

        if not np.allclose(U @ U.conj().T, np.eye(U.shape[0])):
            return None

        dev = qml.device("default.qubit", wires=n_qubits)

        @qml.qnode(dev)
        def apply_u():
            qml.QubitUnitary(U, wires=list(range(n_qubits)))
            return qml.state()
        return apply_u
    # ---------------- ----------------  Question 4 ---------------- ----------------  

    def parameterized_unitary(self):  # 3 points
        dev = qml.device("default.qubit", wires=1)

        @qml.qnode(dev)
        def apply_u_as_rot(phi, theta, omega):

            qml.Rot(phi, theta, omega, wires=0)
            return qml.state()
        return apply_u_as_rot
        

    # ---------------- ----------------  Question 5 ---------------- ----------------  
    
    def classically_controlled(self):  # 3 points
        dev = qml.device("default.qubit", wires=1)

        @qml.qnode(dev)
        def controlled_circuit(b:str):
            """Circuit to apply the X and Z gates based on the 2bit string 'b'

            Args:
                b (str): Bitstring for application
            """
            qml.PauliX(wires=0)
            qml.PauliZ(wires=0)

            if b[0] == '1':
                qml.PauliX(wires=0)
            if b[1] == '1':
                qml.PauliZ(wires=0)

            return qml.state()
        return controlled_circuit
        