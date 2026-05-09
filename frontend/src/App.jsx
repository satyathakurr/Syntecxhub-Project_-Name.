import { useState } from "react";
import axios from "axios";
import "./App.css";

const ROWS = 20;
const COLS = 20;

function App() {

  const createGrid = () => {

    let grid = [];

    for (let row = 0; row < ROWS; row++) {

      let currentRow = [];

      for (let col = 0; col < COLS; col++) {

        currentRow.push({
          row,
          col,
          isWall: false,
          isStart: row === 2 && col === 2,
          isGoal: row === 15 && col === 15,
          isPath: false,
        });
      }

      grid.push(currentRow);
    }

    return grid;
  };

  const [grid, setGrid] = useState(createGrid());

  const toggleWall = (row, col) => {

    const newGrid = [...grid];

    const node = newGrid[row][col];

    if (!node.isStart && !node.isGoal) {
      node.isWall = !node.isWall;
    }

    setGrid(newGrid);
  };

  const solveMaze = async () => {

    const response = await axios.post(
      "http://127.0.0.1:5000/solve",
      {
        grid,
        start: [2, 2],
        goal: [15, 15],
      }
    );

    const path = response.data.path;

    const newGrid = [...grid];

    for (let [row, col] of path) {

      if (
        !newGrid[row][col].isStart &&
        !newGrid[row][col].isGoal
      ) {
        newGrid[row][col].isPath = true;
      }
    }

    setGrid(newGrid);
  };

  return (

    <div className="container">

      <h1>Maze Solver AI</h1>

      <button onClick={solveMaze}>
        Solve Maze
      </button>

      {grid.map((row, rowIndex) => (

        <div key={rowIndex} className="row">

          {row.map((node, colIndex) => (

            <div
              key={colIndex}
              className={`node
                ${node.isWall ? "wall" : ""}
                ${node.isStart ? "start" : ""}
                ${node.isGoal ? "goal" : ""}
                ${node.isPath ? "path" : ""}
              `}
              onClick={() =>
                toggleWall(node.row, node.col)
              }
            />

          ))}

        </div>

      ))}

    </div>
  );
}

export default App;
