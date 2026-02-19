import { useEffect, useState } from "react";

function App() {
  // "state" is React's way of storing data that can change.
  // When state changes, React re-renders the component automatically.
  const [health, setHealth] = useState<string>("checking...");

  // useEffect runs ONCE when the component first appears on screen.
  // We use it to call our backend API and check if it's alive.
  useEffect(() => {
    fetch("http://localhost:8000/api/health")
      .then((res) => res.json())       // parse the JSON response
      .then((data) => setHealth(data.status))  // update state with the result
      .catch(() => setHealth("cannot reach backend"));  // handle errors
  }, []);  // empty array = run only once on mount

  return (
    <div className="min-h-screen flex items-center justify-center bg-gray-100">
      <div className="bg-white p-8 rounded-lg shadow-md text-center">
        <h1 className="text-3xl font-bold text-gray-800 mb-4">
          Car Wash Booking System
        </h1>
        <p className="text-gray-600 mb-2">Phase 1: Scaffolding Complete</p>
        <p className="text-sm">
          Backend status:{" "}
          <span
            className={
              health === "healthy"
                ? "text-green-600 font-bold"
                : "text-red-600"
            }
          >
            {health}
          </span>
        </p>
      </div>
    </div>
  );
}

export default App;
