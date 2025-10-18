<template>
  <div class="container">
    <h1>🥗 营养智能体助手</h1>
    <p class="subtitle">根据年龄、性别和目标生成健康膳食计划</p>

    <form @submit.prevent="getPlan" class="form-box">
      <label>年龄：</label>
      <input v-model="age" type="number" placeholder="请输入年龄" />

      <label>性别：</label>
      <select v-model="sex">
        <option value="male">男</option>
        <option value="female">女</option>
      </select>

      <label>目标：</label>
      <select v-model="goal">
        <option value="balance">均衡饮食</option>
        <option value="weight_loss">减脂</option>
        <option value="muscle_gain">增肌</option>
      </select>

      <button type="submit">生成营养餐</button>
    </form>

    <div v-if="plan" class="plan-box">
      <h3>🍽️ 推荐餐单</h3>
      <pre>{{ plan }}</pre>
    </div>
  </div>
</template>

<script setup>
import { ref } from "vue";

const age = ref("");
const sex = ref("male");
const goal = ref("balance");
const plan = ref("");

async function getPlan() {
  if (!age.value) {
    alert("请填写年龄！");
    return;
  }
  const res = await fetch("http://127.0.0.1:8000/api/plan", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({
      age: parseInt(age.value),
      sex: sex.value,
      goal: goal.value,
    }),
  });
  const data = await res.json();
  plan.value = data.result;
}
</script>

<style>
body {
  background: #f3f4f6;
  margin: 0;
  font-family: "Segoe UI", Arial, sans-serif;
}

.container {
  max-width: 700px;
  margin: 40px auto;
  padding: 20px 30px;
  background: #ffffff;
  border-radius: 16px;
  box-shadow: 0 6px 16px rgba(0, 0, 0, 0.08);
}

h1 {
  text-align: center;
  color: #2c3e50;
  margin-bottom: 5px;
}

.subtitle {
  text-align: center;
  color: #555;
  margin-bottom: 25px;
  font-size: 15px;
}

.form-box {
  display: flex;
  flex-direction: column;
  gap: 12px;
  margin-bottom: 25px;
}

label {
  font-weight: 600;
  color: #333;
}

input,
select {
  padding: 10px;
  border: 1px solid #ccc;
  border-radius: 8px;
  font-size: 15px;
}

button {
  background-color: #4caf50;
  color: white;
  font-size: 16px;
  border: none;
  border-radius: 8px;
  padding: 10px 0;
  cursor: pointer;
  transition: background-color 0.3s;
}

button:hover {
  background-color: #43a047;
}

.plan-box {
  background: #f9fafb;
  color: #222;
  padding: 20px;
  border-radius: 12px;
  border: 1px solid #ddd;
  box-shadow: 0 2px 8px rgba(0, 0, 0, 0.05);
}

.plan-box h3 {
  margin-top: 0;
  color: #2c3e50;
  border-bottom: 1px solid #ddd;
  padding-bottom: 8px;
}

pre {
  color: #333;
  font-size: 16px;
  line-height: 1.6;
  white-space: pre-wrap;
  word-wrap: break-word;
  background: #fff;
  padding: 12px;
  border-radius: 8px;
  border: 1px solid #eee;
}
</style>
