document.getElementById('add-btn').addEventListener('click', addTask);

function addTask() {
const taskInput = document.getElementById('new-task');
const taskText = taskInput.value.trim();
if(taskText === '') return;

const taskList = document.getElementById('task-list');

const li = document.createElement('li');
li.className = 'task';

const span = document.createElement('span');
span.textContent = taskText;
span.addEventListener('click', () => {
span.classList.toggle('completed');
});

const deleteBtn = document.createElement('button');
deleteBtn.textContent = 'X';
deleteBtn.addEventListener('click', () => {
li.remove();
});

li.appendChild(span);
li.appendChild(deleteBtn);

taskList.appendChild(li);

taskInput.value = '';
}