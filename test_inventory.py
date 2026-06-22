import unittest
from inventory import calculate_restock_order

class TestInventorySystem(unittest.TestCase):

    # --- HAPPY PATH TESTS ---
    def test_happy_path_low_velocity(self) -> None:
        """Test standard restocking where velocity is low."""
        # current=40, reorder=50, max=100, high_velocity=False, batch=10
        # base_order = 100 - 40 = 60
        # batch rounding: 60 is already a multiple of 10 -> expected = 60
        result = calculate_restock_order(40, 50, 100, False, 10)
        self.assertEqual(result, 60)

    def test_happy_path_high_velocity(self) -> None:
        """Test restocking math with an added 15% velocity safety premium."""
        # current=40, reorder=50, max=100, high_velocity=True, batch=10
        # base_order = 100 - 40 = 60
        # safety_stock = 60 * 0.15 = 9.0 -> final_qty = 69
        # batch rounding: 69 rounded up to next multiple of 10 -> expected = 70
        result = calculate_restock_order(40, 50, 100, True, 10)
        self.assertEqual(result, 70)

    # --- DEFENSIVE / EDGE-CASE TESTS ---
    def test_invalid_capacity_boundary(self) -> None:
        """Assert that a ValueError is raised if max_capacity <= reorder_point."""
        with self.assertRaises(ValueError):
            calculate_restock_order(10, 50, 40, False, 10)

    def test_negative_stock_values(self) -> None:
        """Assert that negative stock values correctly trigger a ValueError."""
        with self.assertRaises(ValueError):
            calculate_restock_order(-5, 50, 100, False, 10)

    def test_invalid_supplier_batch_size(self) -> None:
        """Assert that zero or negative supplier batch sizes trigger a ValueError."""
        with self.assertRaises(ValueError):
            calculate_restock_order(30, 50, 100, False, 0)

if __name__ == '__main__':
    unittest.main()
