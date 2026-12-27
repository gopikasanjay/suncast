// async lets the function wait for the server
async function predict() {
  // getElementById() finds a box; value reads it
  const read = id => document.getElementById(id).value;
  // the paragraph where we show the answer
  const result = document.getElementById("result");
  // stop if any box is empty
  if (!read("power") || !read("sun") || !read("temp")) {
    result.textContent = "Please fill all three boxes"; // show a message
    return; // leave the function
  }
  // Number() turns text into a number
  const data = { power: Number(read("power")), sun: Number(read("sun")), temp: Number(read("temp")) };
  try { // try this, and catch problems below
    // fetch() sends a request to the backend and await waits for the reply
    const res = await fetch("http://127.0.0.1:5000/predict", {
      method: "POST",                                  // we are sending data
      headers: { "Content-Type": "application/json" }, // the data is JSON
      body: JSON.stringify(data)                       // turn object into JSON text
    });
    const out = await res.json(); // read the JSON reply
    result.textContent = "Power in 1 hour: " + out.prediction; // show it
  } catch (error) { // runs if the request fails
    result.textContent = "Could not reach the backend"; // show a message
  }
}