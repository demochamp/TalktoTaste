import { useEffect, useState } from "react";
import { getRecipes, createRecipe } from "../api/recipeApi";
import { Link } from "react-router-dom";

function Recipes() {
  const [recipes, setRecipes] = useState([]);

  useEffect(() => {
    loadRecipes();
  }, []);

  const loadRecipes = async () => {
    const data = await getRecipes();
    setRecipes(data);
  };

  const addSampleRecipe = async () => {
    await createRecipe({
      title: "Paneer Butter Masala",
      ingredients: ["Paneer", "Butter", "Tomato", "Cream"],
      instructions: ["Heat butter", "Add tomato", "Add paneer"],
    });

    loadRecipes();
  };

  return (
    <div style={{ padding: 40 }}>
      <h1>🍽 TalktoTaste Recipes</h1>

      <button onClick={addSampleRecipe}>Add Sample Recipe</button>

      <ul>
        {recipes.map((r) => (
          <li key={r._id}>
            {r.title}{" "}
            <Link to={`/recipes/${r._id}/edit`}>Edit</Link>
          </li>
        ))}
      </ul>
    </div>
  );
}

export default Recipes;
