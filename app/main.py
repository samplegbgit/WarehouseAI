from utils.loader import load_inventory
from analyzer import inventory_report

data = load_inventory("../data/inventory.csv")

inventory_report(data)