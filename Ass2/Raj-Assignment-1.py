import numpy as np
import pennylane as qml

# Here are the vector representations of |0> and |1>, for convenience
ket_0 = np.array([1, 0])
ket_1 = np.array([0, 1])


def normalize_state(alpha, beta):
    """Compute a normalized quantum state given arbitrary amplitudes.

    Args:
        alpha (complex): The amplitude associated with the |0> state.
        beta (complex): The amplitude associated with the |1> state.

    Returns:
        np.array[complex]: A vector (numpy array) with 2 elements that represents
        a normalized quantum state.
    """

    ##################
    # YOUR CODE HERE #
    ##################

    # CREATE A VECTOR [a', b'] BASED ON alpha AND beta SUCH THAT |a'|^2 + |b'|^2 = 1
    norm = np.sqrt(np.abs(alpha)**2 + np.abs(beta)**2)
    return np.array([alpha, beta]) / norm
    # RETURN A VECTOR
    

def inner_product(state_1, state_2):
    """Compute the inner product between two states.

    Args:
        state_1 (np.array[complex]): A normalized quantum state vector
        state_2 (np.array[complex]): A second normalized quantum state vector

    Returns:
        complex: The value of the inner product <state_1 | state_2>.
    """

    ##################
    # YOUR CODE HERE #
    ##################

    # COMPUTE AND RETURN THE INNER PRODUCT
    return np.vdot(state_1, state_2)

def measure_state(state, num_meas):
    """Simulate a quantum measurement process.

    Args:
        state (np.array[complex]): A normalized qubit state vector.
        num_meas (int): The number of measurements to take

    Returns:
        np.array[int]: A set of num_meas samples, 0 or 1, chosen according to the probability
        distribution defined by the input state.
    """

    ##################
    # YOUR CODE HERE #
    ##################

    # COMPUTE THE MEASUREMENT OUTCOME PROBABILITIES
    p0 = np.abs(state[0])**2
    p1 = np.abs(state[1])**2
    
    # RETURN A LIST OF SAMPLE MEASUREMENT OUTCOMES
    return np.random.choice([0, 1], size=num_meas, p=[p0, p1])


def apply_u(state,U):
    """Apply a quantum operation.

    Args:
        state (np.array[complex]): A normalized quantum state vector.
        U (np.array[complex]): A 2x2 unitary matrix representing the quantum operation.

    Returns:
        np.array[complex]: The output state after applying U.
    """ 
    ##################
    # YOUR CODE HERE #
    ##################

    # APPLY U TO THE INPUT STATE AND RETURN THE NEW STATE
    return np.dot(U, state)


def initialize_state():
    """Prepare a qubit in state |0>.

    Returns:
        np.array[float]: the vector representation of state |0>.
    """

    ##################
    # YOUR CODE HERE #
    ##################

    # PREPARE THE STATE |0>
    return np.array([1, 0], dtype=complex)


def quantum_sim(U):
    """Use the functions above to implement the quantum algorithm described above.

    Try and do so using three lines of code or less!
    
    Args:
        U (np.array[complex]): A 2x2 unitary matrix representing the quantum operation.
    Returns:
        np.array[int]: the measurement results after running the algorithm 100 times
    """
    ##################
    # YOUR CODE HERE #
    ##################
    # PREPARE THE STATE, APPLY U, THEN TAKE 100 MEASUREMENT SAMPLES
    state = initialize_state()
    final_state = apply_u(state, U)
    return measure_state(final_state, 100)