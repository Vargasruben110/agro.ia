async function askQuestion() {
    const question = document.getElementById("question").value;
    const responseDiv = document.getElementById("response");

    if (!question.trim()) {
        alert("Por favor, escribe una pregunta.");
        return;
    }

    try {
        const res = await fetch("http://127.0.0.1:8000/ask", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({ question: question })
        });

        const data = await res.json();
        responseDiv.innerText = data.respuesta;
        responseDiv.style.display = "block";
    } catch (error) {
        responseDiv.innerText = "Error al conectar con la IA. ¿Está el servidor corriendo?";
        responseDiv.style.display = "block";
    }
}