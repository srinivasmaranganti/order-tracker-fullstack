import logo from './logo.svg';
import './App.css';
import {useState, useEffect} from "react";


function App() {
  const [count, setCount] = useState(0);

  const loadCount = async () =>{
    const res = await fetch("https://localhost:7203/api/order/count");
    const data = await res.json();
    setCount(data.totalOrders);
  };

  const createOrder = async () => {
    const res = await fetch("https://localhost:7203/api/order", {
      method: "POST"
    });
    const data = await res.json();
    setCount(data.totalOrders);
  };

  useEffect(() => {
    
    loadCount();
  
  },[]);

  useEffect(() => {
  let minutes = 0;

  const interval = setInterval(() => {
    minutes++;
    createOrder();
    loadCount();

    if (minutes >= 5) {
      clearInterval(interval);
    }
  }, 60 * 1000);

  return () => clearInterval(interval);
}, []);

  
  return (
    <div className="App">
      <header className="App-header">
        <img src={logo} className="App-logo" alt="logo" />
        <p>
          Orders count: {count}
        </p>
        <button onClick={createOrder}>Create Order</button>
      </header>
    </div>
  );
}

export default App;
