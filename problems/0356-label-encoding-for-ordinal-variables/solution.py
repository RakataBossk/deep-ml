def label_encode_ordinal(values: list, order: list) -> list:
    """
    Encode ordinal categorical values to integers based on specified order.
    
    Args:
        values: List of categorical values to encode
        order: List specifying the order of categories from lowest (0) to highest
    
    Returns:
        List of integers representing the encoded values
    """
    values_copy = values
    order_copy = order
    label = []
    
    for _ in range(len(values_copy)):
        label.append(-1)

    if not values_copy:
        return []
    
    for i in range(len(values_copy)):
        for j in range(len(order_copy)):
            if values_copy[i] == order_copy[j]:
                label[i] = j
    
    return label