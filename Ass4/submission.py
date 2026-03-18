import numpy as np
import pennylane as qml


class BombV1:
    """ Class defining the behaviour of the EV Bomb for the single qubit Hadamard solution.
    """
    def __init__(self,isDud:bool):
        """_summary_

        Args:
            isBomb (bool): Flag defining if the bomb is a dud or not
        """
        ## Correctly set the class variable
        self.isDud = isDud

    def __call__(self): # Read more about the special `__call__` method to understand how to use it later 
        """ Method to run when bomb is called.
        """
        # Apply a midcircuit measurement if the bomb is not a dud.
        # Apply a qml.Hadamard gate if the measurement is |0>. (HINT: Look at qml.cond) 
        # This represents the state being destroyed if the bomb is not a dud and |1> is measured.
        if self.isDud:
            qml.Hadamard(wires=0)
        else:
            m0 = qml.measure(0)
            qml.cond(m0 == 0, qml.Hadamard)(wires=0)
        return None

class BombV2:
    """ Class defining the behaviour of the EV Bomb for the multi-qubit efficient rotation setting
    """
    def __init__(self,isDud:bool):
        """_summary_

        Args:
            isBomb (bool): Flag defining if the bomb is a dud or not
        """
        ## Correctly set the class variable
        self.isDud = isDud


    def __call__(self): # Read more about the special `__call__` method to understand how to use it later 
        """ Method to run when bomb is called.
        """
        # Apply a mid-circuit measurement with state reset if bomb is not a dud. 
        # Apply a qml.X gate to the 2nd qubit if |1> is measured. (HINT: Look at qml.cond)
        if not self.isDud:
            m0 = qml.measure(0, reset=True)
            qml.cond(m0 == 1, qml.PauliX)(wires=1)
        return None

class EV_Bomb_Tester:
    def __init__(self):
        # Define a single qubit device "default.qubit" backend
        self.dev1 = qml.device("default.qubit", wires=1)
        # Define a 2 qubit device "lightning.qubit" backend that has a 100 shots
        self.dev2 = qml.device("lightning.qubit", wires=2, shots=100)

    def split_detector(self):
        """ Creates quantum circuit to test for EV-Bomb via beam splitting.

        Returns:
            qml.QNode : Tester Circuit 
        """
        ## Initialize the QNode with the correct device
        @qml.qnode(self.dev1,  mcm_method="tree-traversal") ## Do not remove mcm_method
        def ev_bomb_tester(bomb):
            # Create the superposition: (|0> + |1>) / sqrt(2)
            qml.Hadamard(wires=0)
            
            # Apply the bomb function
            bomb()

            # We return the probability of the final state
            return qml.probs(wires=0)
        return ev_bomb_tester
    
    def probs_detector_split(self,configs:list[bool]) -> tuple[list[float],list[float]]:
        """ Function to compute probabilities for the EV-Bomb via beam splitting for a set of configs
        Args:
            configs (list[bool]): List of configs to test in the format [True,False,...]

        Returns:
            tuple[list[float], list[float]]: Lists of probabilities of |0> and |1> 
        """
        p_0 = []
        p_1 = []
        # Load the split detector EV_Bomb_Tester circuit 
        ev_bomb_tester = self.split_detector()
        # Iterate over the configs and compute the probabilities
        for conf in configs:
            # Initialize the correct bomb and run the circuit
            bomb = BombV1(conf)
            probs = ev_bomb_tester(bomb)

            # Correctly append the probabilities to the lists
            p_0.append(probs[0])
            p_1.append(probs[1])
        return p_0,p_1
    
    def efficient_detector(self):
        """ Creates quantum circuit to test for EV-Bomb via multiple rotations.

        Returns:
            qml.QNode : Tester Circuit 
        """
        ## Initialize the QNode with the correct device
        @qml.qnode(self.dev2)
        def ev_bomb_tester(bomb,n:int):
            ## Correctly define the rotation angle
            theta = np.pi / n
            
            ## Apply the rotations and measurements
            for _ in range(n):
                qml.RY(theta, wires=0)
                bomb()
            
            ## Return the probabilities for both qubits independently 'return qml.probs(...),qml.probs(...)' 
            return qml.probs(wires=0), qml.probs(wires=1)
        return ev_bomb_tester
    
    def probs_detector_efficient(self,configs:list[dict]) -> tuple[list[float],list[float]]:
        """ Function to compute probabilities for the EV-Bomb via multiple rotations for a set of configs
        Args:
            configs (list[dict]): List of configs to test in the format [{"n":100,"isDud":True},...]

        Returns:
            tuple[list[float], list[float]]: Lists of probabilities of bomb and explosion 
        """
        p_bomb = []
        p_explosion = []
        # Load the efficient detector EV_Bomb_Tester circuit 
        ev_bomb_tester = self.efficient_detector()
        # Iterate over the configs and compute the probabilities
        for conf in configs:
            # Initialize the correct bomb and run the circuit
            bomb = BombV2(conf["isDud"])
            probs_main, probs_aux = ev_bomb_tester(bomb, conf["n"])
            
            # Correctly append the probabilities to the lists
            p_explosion.append(probs_aux[1])
            p_bomb.append(probs_main[0])
        return p_bomb,p_explosion
        