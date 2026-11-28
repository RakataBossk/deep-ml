import numpy as np

def min_max(x: list[float]) -> list[float]:
    """
    Perform Min-Max normalization to scale values to [0, 1].
    
    Args:
        x: A list of numerical values
    
    Returns:
        A new list with values normalized to [0, 1]
    """

    # Version sans numpy

    #x_copy = x
    #x_normalized = []
    #x_min = min(x_copy)
    #x_max = max(x_copy)
#
    #if x_min == x_max:
    #    for _, _ in enumerate(x_copy):
    #        x_normalized.append(0)
    #    return x_normalized
#
    #for _, elem in enumerate(x_copy):
    #    x_normalized.append((elem-x_min)/(x_max-x_min))
#
    #return x_normalized

    # Version avec numpy

    x_copy = np.array(x)
    x_min = min(x_copy)
    x_max = max(x_copy)

    if x_max == x_min:
        return np.zeros(x_copy.shape)

    return (x_copy-x_min)/(x_max-x_min)
    