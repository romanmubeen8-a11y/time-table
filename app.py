<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Time Table App</title>
  <style>
    body {
      font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
      background: #f5f5f5;
      margin: 0;
      padding: 20px;
    }

    h1 {
      text-align: center;
      color: #333;
    }

    table {
      width: 100%;
      border-collapse: collapse;
      margin-top: 20px;
      background-color: white;
      box-shadow: 0 2px 8px rgba(0,0,0,0.1);
    }

    th, td {
      border: 1px solid #ddd;
      padding: 12px;
      text-align: center;
    }

    th {
      background-color: #007BFF;
      color: white;
    }

    td input {
      width: 90%;
      padding: 6px;
      border: none;
      text-align: center;
    }

    td input:focus {
      outline: 2px solid #007BFF;
      background-color: #eef6ff;
    }

    #saveBtn {
      display: block;
      margin: 20px auto;
      padding: 10px 25px;
      background-color: #28a745;
      color: white;
      border: none;
      cursor: pointer;
      font-size: 16px;
      border-radius: 4px;
    }

    #saveBtn:hover {
      background-color: #218838;
    }
  </style>
</head>
<body>

  <h1>Weekly Time Table</h1>

  <table id="timeTable">
    <thead>
      <tr>
        <th>Time</th>
        <th>Monday</th>
        <th>Tuesday</th>
        <th>Wednesday</th>
        <th>Thursday</th>
        <th>Friday</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <td>8:00 - 9:00</td>
        <td><input type="text" placeholder="Enter subject"></td>
        <td><input type="text" placeholder="Enter subject"></td>
        <td><input type="text" placeholder="Enter subject"></td>
        <td><input type="text" placeholder="Enter subject"></td>
        <td><input type="text" placeholder="Enter subject"></td>
      </tr>
      <tr>
        <td>9:00 - 10:00</td>
        <td><input type="text"></td>
        <td><input type="text"></td>
        <td><input type="text"></td>
        <td><input type="text"></td>
        <td><input type="text"></td>
      </tr>
      <tr>
        <td>10:00 - 11:00</td>
        <td><input type="text"></td>
        <td><input type="text"></td>
        <td><input type="text"></td>
        <td><input type="text"></td>
        <td><input type="text"></td>
      </tr>
      <tr>
        <td>11:00 - 12:00</td>
        <td><input type="text"></td>
        <td><input type="text"></td>
        <td><input type="text"></td>
        <td><input type="text"></td>
        <td><input type="text"></td>
      </tr>
    </tbody>
  </table>

  <button id="saveBtn">💾 Save Time Table</button>

  <script>
    const saveBtn = document.getElementById('saveBtn');
    const inputs = document.querySelectorAll('#timeTable input');

    // Load saved data
    window.onload = () => {
      inputs.forEach((input, index) => {
        const savedValue = localStorage.getItem('cell_' + index);
        if (savedValue) input.value = savedValue;
      });
    };

    // Save to localStorage
    saveBtn.addEventListener('click', () => {
      inputs.forEach((input, index) => {
        localStorage.setItem('cell_' + index, input.value);
      });
      alert('Time Table Saved Successfully!');
    });
  </script>

</body>
</html>
