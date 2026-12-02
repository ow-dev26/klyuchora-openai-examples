import OpenAI from "openai";

const client = new OpenAI({
  baseURL: "https://klyuchora.ru/v1",
  apiKey: process.env.KLYUCHORA_API_KEY,
});

const prompt = process.argv[2] ?? "Привет";
const response = await client.chat.completions.create({
  model: process.env.KLYUCHORA_MODEL,
  messages: [{ role: "user", content: prompt }],
  max_tokens: 200,
});
console.log(response.choices[0].message.content);
