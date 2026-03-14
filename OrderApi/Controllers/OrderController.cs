using Microsoft.AspNetCore.Http;
using Microsoft.AspNetCore.Mvc;
using OrderApi.Repositories;

namespace OrderApi.Controllers;


[Route("api/[controller]")]
[ApiController]
public class OrderController : ControllerBase
{
    private readonly OrderRepository _repo;

    public OrderController(OrderRepository repo)
    {
        _repo = repo;
    }

    [HttpPost]
    public IActionResult CreateOrder()
    {
        var count = _repo.CreateOrder();
        return Ok(new { message = "order created", totalOrders= count});
    }

    [HttpGet("count")]
    public IActionResult GetCount()
    {
        return Ok(new {totalOrders = _repo.GetOrderCount()});
    }
}
