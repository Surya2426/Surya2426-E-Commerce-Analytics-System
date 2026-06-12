-- Find all customers who have placed orders worth more than ₹50,000.
SELECT CustomerID, SUM(TotalAmount) AS TotalSpent
FROM Orders
GROUP BY CustomerID
HAVING SUM(TotalAmount) > 50000;

-- Retrieve all orders placed in the last 30 days.
SELECT *
FROM Orders
WHERE OrderDate >= CURDATE() - INTERVAL 30 DAY;

-- Find the total number of customers available in each city.
SELECT City, COUNT(*) AS TotalCustomers
FROM Addresses
GROUP BY City;

-- Display all products belonging to the Electronics category.
SELECT p.*
FROM Products p
JOIN Categories c ON p.CategoryID = c.CategoryID
WHERE c.CategoryName = 'Electronics';

-- Find the total number of orders placed by each customer.
SELECT CustomerID, COUNT(*) AS TotalOrders
FROM Orders
GROUP BY CustomerID;

-- Retrieve customers who have never placed an order.
SELECT c.*
FROM Customers c
LEFT JOIN Orders o ON c.CustomerID = o.CustomerID
WHERE o.OrderID IS NULL;

-- Find all orders where the total amount exceeds ₹25,000.
SELECT *
FROM Orders
WHERE TotalAmount > 25000;

-- Display the top 10 highest-value orders.
SELECT *
FROM Orders
ORDER BY TotalAmount DESC
LIMIT 10;

-- Find the total available stock in each warehouse.
SELECT WarehouseID, SUM(AvailableStock) AS TotalStock
FROM Inventory
GROUP BY WarehouseID;

-- Retrieve all orders with status = 'Cancelled'.
SELECT *
FROM Orders
WHERE OrderStatus = 'Cancelled';

-- Find the average order value for each customer.
SELECT CustomerID, AVG(TotalAmount) AS AverageOrderValue
FROM Orders
GROUP BY CustomerID;

-- Retrieve suppliers providing more than 50 products.
SELECT SupplierID, COUNT(*) AS ProductCount
FROM Products
GROUP BY SupplierID
HAVING COUNT(*) > 50;

-- Find the total number of products sold for each category.
SELECT c.CategoryName,
       SUM(oi.Quantity) AS TotalSold
FROM OrderItems oi
JOIN Products p ON oi.ProductID = p.ProductID
JOIN Categories c ON p.CategoryID = c.CategoryID
GROUP BY c.CategoryName;

-- Display all products with stock quantity below 50.
SELECT *
FROM Products
WHERE StockQuantity < 50;

-- Find customers who have placed more than 5 orders.
SELECT CustomerID,
       COUNT(*) AS OrdersPlaced
FROM Orders
GROUP BY CustomerID
HAVING COUNT(*) > 5;

-- Retrieve categories having more than 100 products.
SELECT CategoryID,
       COUNT(*) AS ProductCount
FROM Products
GROUP BY CategoryID
HAVING COUNT(*) > 100;

-- Find all product reviews with ratings below 3.
SELECT *
FROM Reviews
WHERE Rating < 3;

-- Display the latest 20 orders placed.
SELECT *
FROM Orders
ORDER BY OrderDate DESC
LIMIT 20;

-- Find the total revenue generated from delivered orders.
SELECT SUM(TotalAmount) AS TotalRevenue
FROM Orders
WHERE OrderStatus = 'Delivered';

-- Retrieve the count of orders grouped by order status.
SELECT OrderStatus,
       COUNT(*) AS TotalOrders
FROM Orders
GROUP BY OrderStatus;

-- Find the top 10 customers based on total spending.
SELECT CustomerID,
       SUM(TotalAmount) AS TotalSpending
FROM Orders
GROUP BY CustomerID
ORDER BY TotalSpending DESC
LIMIT 10;

-- Calculate category-wise revenue generated from sales.
SELECT c.CategoryName,
       SUM(oi.Quantity * oi.UnitPrice) AS Revenue
FROM OrderItems oi
JOIN Products p ON oi.ProductID = p.ProductID
JOIN Categories c ON p.CategoryID = c.CategoryID
GROUP BY c.CategoryName;

-- Find the top 10 best-selling products.
SELECT ProductID,
       SUM(Quantity) AS UnitsSold
FROM OrderItems
GROUP BY ProductID
ORDER BY UnitsSold DESC
LIMIT 10;

-- Retrieve products that have never been ordered.
SELECT ProductID, ProductName
FROM Products
WHERE ProductID NOT IN
(
    SELECT ProductID
    FROM OrderItems
);

-- Find customers whose average order value exceeds ₹10,000.
SELECT CustomerID,
       AVG(TotalAmount) AS AverageValue
FROM Orders
GROUP BY CustomerID
HAVING AVG(TotalAmount) > 10000;

-- Calculate monthly sales revenue for the last 12 months.
SELECT YEAR(OrderDate) AS Year,
       MONTH(OrderDate) AS Month,
       SUM(TotalAmount) AS Revenue
FROM Orders
WHERE OrderDate >= CURDATE() - INTERVAL 12 MONTH
GROUP BY YEAR(OrderDate),
         MONTH(OrderDate);

-- Find the most frequently used payment method.
SELECT PaymentMethod,
       COUNT(*) AS UsageCount
FROM Payments
GROUP BY PaymentMethod
ORDER BY UsageCount DESC
LIMIT 1;

-- Retrieve warehouse-wise stock valuation.
SELECT i.WarehouseID,
       SUM(i.AvailableStock * p.Price) AS StockValue
FROM Inventory i
JOIN Products p ON i.ProductID = p.ProductID
GROUP BY i.WarehouseID;

-- Find the percentage of cancelled orders.
SELECT
(COUNT(*) * 100.0 /
 (SELECT COUNT(*) FROM Orders))
AS CancelledPercentage
FROM Orders
WHERE OrderStatus = 'Cancelled';

-- Identify customers who placed orders in multiple cities.
SELECT CustomerID,
       COUNT(DISTINCT City) AS CityCount
FROM Addresses
GROUP BY CustomerID
HAVING COUNT(DISTINCT City) > 1;

-- Find products generating the highest revenue.
SELECT p.ProductID,
       p.ProductName,
       SUM(oi.Quantity * oi.UnitPrice) AS Revenue
FROM OrderItems oi
JOIN Products p ON oi.ProductID = p.ProductID
GROUP BY p.ProductID, p.ProductName
ORDER BY Revenue DESC;

-- Calculate average product rating category-wise.
SELECT c.CategoryName,
       AVG(r.Rating) AS AverageRating
FROM Reviews r
JOIN Products p ON r.ProductID = p.ProductID
JOIN Categories c ON p.CategoryID = c.CategoryID
GROUP BY c.CategoryName;

-- Retrieve suppliers whose products generated revenue above ₹1,00,000.
SELECT p.SupplierID,
       SUM(oi.Quantity * oi.UnitPrice) AS Revenue
FROM OrderItems oi
JOIN Products p ON oi.ProductID = p.ProductID
GROUP BY p.SupplierID
HAVING Revenue > 100000;

-- Find the top 5 categories based on units sold.
SELECT c.CategoryName,
       SUM(oi.Quantity) AS UnitsSold
FROM OrderItems oi
JOIN Products p ON oi.ProductID = p.ProductID
JOIN Categories c ON p.CategoryID = c.CategoryID
GROUP BY c.CategoryName
ORDER BY UnitsSold DESC
LIMIT 5;

-- Calculate the total return requests grouped by return reason.
SELECT Reason,
       COUNT(*) AS TotalReturns
FROM Returns
GROUP BY Reason;

-- Create a View to display Customer Sales Summary including total orders, total spending, and average order value.
CREATE VIEW CustomerSalesSummary AS
SELECT CustomerID,
       COUNT(*) AS TotalOrders,
       SUM(TotalAmount) AS TotalSpent,
       AVG(TotalAmount) AS AverageOrderValue
FROM Orders
GROUP BY CustomerID;

-- Create a Stored Procedure to retrieve complete order history for a given CustomerID.
DELIMITER $$
CREATE PROCEDURE GetCustomerOrders(IN CustID INT)
BEGIN
    SELECT *
    FROM Orders
    WHERE CustomerID = CustID;
END $$
DELIMITER ;

-- Create a Trigger to prevent product stock quantity from becoming negative during updates.
DELIMITER $$
CREATE TRIGGER PreventNegativeStock
BEFORE UPDATE ON Products
FOR EACH ROW
BEGIN
    IF NEW.StockQuantity < 0 THEN
        SIGNAL SQLSTATE '45000'
        SET MESSAGE_TEXT = 'Stock quantity cannot be negative';
    END IF;
END $$
DELIMITER ;