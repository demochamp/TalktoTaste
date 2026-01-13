import { useParams } from "react-router-dom";
import { useState, useEffect } from "react";

function EditRecipe() {
    const { id } = useParams();

    const [name, setName] = useState("");
    const [cuisine, setCuisine] = useState("");
    const [loading, setLoading] = useState(true);

    // 1️⃣ Get existing recipe
    useEffect(() => {
        fetch(`http://127.0.0.1:8000/api/recipes/${id}`)
            .then((res) => res.json())
            .then((data) => {
                setName(data.title || "");
                setCuisine(data.cuisine || "");
                setLoading(false);
            });
    }, [id]);

    // 2️⃣ Update recipe
    const updateRecipe = async (e) => {
        e.preventDefault();

        await fetch(`http://127.0.0.1:8000/api/recipes/${id}`, {
            method: "PUT",
            headers: {
                "Content-Type": "application/json",
            },
            body: JSON.stringify({
                title: name,
                cuisine,
            }),
        });

        alert("Recipe updated successfully!");
    };

    if (loading) return <p>Loading...</p>;

    return (
        <form onSubmit={updateRecipe}>
            <h2>Edit Recipe</h2>

            <input
                value={name}
                onChange={(e) => setName(e.target.value)}
                placeholder="Recipe name"
            />

            <input
                value={cuisine}
                onChange={(e) => setCuisine(e.target.value)}
                placeholder="Cuisine"
            />

            <button type="submit">Update</button>
        </form>
    );
}

export default EditRecipe;
