import math

def calculate_restock_order(
    current_stock: int,
    reorder_point: int,
    max_capacity: int,
    high_velocity: bool,
    supplier_batch_size: int
) -> int:
    """
    Calculates the precise quantity of stock units to reorder from a supplier
    based on current stock levels, velocity premiums, and supplier constraints.
    """
    # --- TECHNICAL CODE STANDARDS: DEFENSIVE INPUT VALIDATION ---
    # 1. Type verification checks
    if not isinstance(current_stock, int) or isinstance(current_stock, bool):
        raise TypeError("current_stock must be an integer.")
    if not isinstance(reorder_point, int) or isinstance(reorder_point, bool):
        raise TypeError("reorder_point must be an integer.")
    if not isinstance(max_capacity, int) or isinstance(max_capacity, bool):
        raise TypeError("max_capacity must be an integer.")
    if not isinstance(supplier_batch_size, int) or isinstance(supplier_batch_size, bool):
        raise TypeError("supplier_batch_size must be an integer.")
    if not isinstance(high_velocity, bool):
        raise TypeError("high_velocity must be a boolean value.")

    # 2. Value boundary checks
    if max_capacity <= reorder_point:
        raise ValueError("max_capacity must be strictly greater than reorder_point.")
        
    if current_stock < 0 or reorder_point < 0 or max_capacity < 0:
        raise ValueError("Current stock, reorder point, and max capacity values cannot be negative.")
        
    if supplier_batch_size <= 0:
        raise ValueError("supplier_batch_size must be a strictly positive integer greater than zero.")

    # --- BUSINESS LOGIC IMPLEMENTATION ---
    # Check if inventory has dropped below the reorder point
    if current_stock >= reorder_point:
        return 0

    # Base Order Quantity: Calculate units needed to bring stock up to max capacity
    base_order = max_capacity - current_stock

    # Velocity Premium: If high-velocity, add an additional 15% safety stock (rounded up)
    if high_velocity:
        safety_stock = math.ceil(base_order * 0.15)
        final_order_quantity = base_order + safety_stock
    else:
        final_order_quantity = base_order

    # Supplier Constraints: Round the order quantity up to the nearest multiple of supplier_batch_size
    # Formula: ceil(quantity / batch_size) * batch_size safely handles groupings
    batches_needed = math.ceil(final_order_quantity / supplier_batch_size)
    supplier_total_order = batches_needed * supplier_batch_size

    return supplier_total_order
