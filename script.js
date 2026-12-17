
let matrix;
let score = 0;

let best = Number(localStorage.getItem("bestScore")) || 0;

const board = document.getElementById("game-board");
const scoreDisplay = document.getElementById("score");
const bestDisplay = document.getElementById("best");
const message = document.getElementById("message");

function startGame() {
    matrix = Array.from({ length: 4 }, () => [0, 0, 0, 0]);

    score = 0;
    message.textContent = "";

    addNumber();
    addNumber();

    displayBoard();
}

function addNumber() {
    let emptyCells = [];

    for (let i = 0; i < 4; i++) {
        for (let j = 0; j < 4; j++) {
            if (matrix[i][j] === 0) {
                emptyCells.push([i, j]);
            }
        }
    }

    if (emptyCells.length === 0) return;

    let [i, j] = emptyCells[
        Math.floor(Math.random() * emptyCells.length)
    ];

    matrix[i][j] = Math.random() < 0.9 ? 2 : 4;
}

function displayBoard() {
    board.innerHTML = "";

    for (let i = 0; i < 4; i++) {
        for (let j = 0; j < 4; j++) {

            let cell = document.createElement("div");

            cell.className = "cell";
            cell.textContent = matrix[i][j] || "";
            cell.dataset.value = matrix[i][j];

            board.appendChild(cell);
        }
    }

    scoreDisplay.textContent = score;
    bestDisplay.textContent = best;
}

function slideLeft(row) {
    let numbers = row.filter(n => n !== 0);
    let result = [];

    let i = 0;

    while (i < numbers.length) {

        if (
            i + 1 < numbers.length &&
            numbers[i] === numbers[i + 1]
        ) {
            let merged = numbers[i] * 2;

            result.push(merged);
            score += merged;

            i += 2;
        } else {
            result.push(numbers[i]);
            i++;
        }
    }

    while (result.length < 4) {
        result.push(0);
    }

    return result;
}

function move(direction) {
    let oldMatrix = matrix.map(row => [...row]);

    if (direction === "left" || direction === "right") {

        for (let i = 0; i < 4; i++) {

            let row = [...matrix[i]];

            if (direction === "right") {
                row.reverse();
            }

            row = slideLeft(row);

            if (direction === "right") {
                row.reverse();
            }

            matrix[i] = row;
        }

    } else {

        for (let j = 0; j < 4; j++) {

            let column = [];

            for (let i = 0; i < 4; i++) {
                column.push(matrix[i][j]);
            }

            if (direction === "down") {
                column.reverse();
            }

            column = slideLeft(column);

            if (direction === "down") {
                column.reverse();
            }

            for (let i = 0; i < 4; i++) {
                matrix[i][j] = column[i];
            }
        }
    }

    let changed = JSON.stringify(oldMatrix) !== JSON.stringify(matrix);

    if (changed) {
        addNumber();

        if (score > best) {
            best = score;
            localStorage.setItem("bestScore", best);
        }
    }

    displayBoard();

    if (!hasMoves()) {
        message.textContent = "Game Over! Press New Game to restart.";
    }
}

function hasMoves() {
    for (let i = 0; i < 4; i++) {
        for (let j = 0; j < 4; j++) {

            if (matrix[i][j] === 0) return true;

            if (i + 1 < 4 &&
                matrix[i][j] === matrix[i + 1][j]) {
                return true;
            }

            if (j + 1 < 4 &&
                matrix[i][j] === matrix[i][j + 1]) {
                return true;
            }
        }
    }

    return false;
}

// Keyboard controls
document.addEventListener("keydown", function(event) {

    const keys = {
        ArrowLeft: "left",
        ArrowRight: "right",
        ArrowUp: "up",
        ArrowDown: "down",
        a: "left",
        d: "right",
        w: "up",
        s: "down"
    };

    let direction = keys[event.key];

    if (direction) {
        event.preventDefault();

        if (hasMoves() && message.textContent === "") {
            move(direction);
        }
    }
});

// Restart button
document.getElementById("restart").addEventListener("click", startGame);

// Start the game
startGame();
