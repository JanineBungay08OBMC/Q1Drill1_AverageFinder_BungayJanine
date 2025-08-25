from pyscript import document 

# Function to compute the average of two scores
def computeAverage(event):
    s1 = document.getElementById("score1").value
    s2 = document.getElementById("score2").value

    # Check if inputs are empty
    if s1 == "" or s2 == "":
        document.getElementById("result").innerHTML = "⚠️ Please enter both scores."
        return

    score1 = float(s1)
    score2 = float(s2)

    average = (score1 + score2) / 2   # calculate average

    # Check if passed or failed
    if average >= 75:
        status = f"<span class='passed'>✅ Passed</span>"
    else:
        status = f"<span class='failed'>❌ Failed</span>"

    # Display result
    document.getElementById("result").innerHTML = f"Average: {average:.1f}<br>Result: {status}"
