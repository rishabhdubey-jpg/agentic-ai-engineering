// # Part B: Rewrite a JS script in Python

// # This is the TypeScript async skill from last time, now translated. Here's the script. Don't run it in your head, just read it and understand what it does.


async function main() {
  try {
    const response = await fetch("https://jsonplaceholder.typicode.com/users");
    if (!response.ok) {
      throw new Error(`HTTP error: ${response.status}`);
    }
    const users = await response.json();

    // 1. Print the first 5 users as: "1 - Leanne Graham (email)"
    for (const user of users.slice(0, 5)) {
      console.log(`${user.id} - ${user.name} (${user.email})`);
    }

    // 2. Count how many users live in each city
    const cityCount = {};
    for (const user of users) {
      const city = user.address.city;
      cityCount[city] = (cityCount[city] || 0) + 1;
    }
    console.log(cityCount);

    // 3. List of company names, sorted A to Z
    const companies = users.map(u => u.company.name).sort();
    console.log(companies);
  } catch (error) {
    console.error("Failed:", error.message);
  }
}

main();

// # Your task: write users.py that does the exact same three things.

// # Setup you need: pip install requests (inside your venv). Python needs this library for web calls.