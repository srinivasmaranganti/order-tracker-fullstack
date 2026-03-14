namespace OrderApi.Repositories;

public class OrderRepository
{
    private int _orderCount= 0;

    public int CreateOrder()
    {
        _orderCount++;
        return _orderCount;
    }

    public int GetOrderCount() => _orderCount;
}
