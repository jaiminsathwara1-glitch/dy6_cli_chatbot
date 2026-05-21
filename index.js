const Groq = require("groq-sdk");

const groq = new Groq({
    apiKey: process.env.GROQ_API_KEY || "your-api-key-here",
});

async function main() {
    const response = await groq.chat.completions.create({
        model: "llama-3.3-70b-versatile",
        messages: [
            {
                role: "user",
                content: "Hello from Node.js",
            },
        ],
    });

    console.log(response.choices[0].message.content);
}

main();