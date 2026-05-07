---
slug: variables-exercises
title: Exercises — Python fundamentals
section: Python Lessons
section_id: python
order: 7
---

This page collects **103 short exercises** organised by topic. Use the search box to find an exercise by keyword, click a category to focus on a chapter, or pick tags to combine criteria.

!!! warning "Read-only by default"
    The Colab notebooks linked from this textbook open as **read-only**. Save a copy in your Drive (**File → Save a copy in Drive**) so your work is preserved and can be submitted through Classroom later.

<div class="ex-toolbar">
  <div class="ex-search-wrap">
    <svg class="ex-search-icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="11" cy="11" r="7"/><line x1="21" y1="21" x2="16.65" y2="16.65"/></svg>
    <input id="ex-search" type="search" placeholder="Search by number, topic, code…" aria-label="Search exercises">
    <button id="ex-clear" class="ex-clear" type="button" aria-label="Clear filters">Reset</button>
  </div>
  <div class="ex-counter" id="ex-counter">Showing all 103 exercises</div>
  <div class="ex-cats" role="tablist" aria-label="Filter by category">
    <button class="ex-cat is-active" data-cat="all" type="button">All <span class="ex-cat-n">103</span></button>
    <button class="ex-cat" data-cat="operators" type="button" title="Practice with numeric / string types, arithmetic, integer division, modulo.">Operators and types <span class="ex-cat-n">14</span></button>
    <button class="ex-cat" data-cat="variables" type="button" title="Naming, reassignment, tracing, and word problems with raw data.">Variables and Assignment <span class="ex-cat-n">41</span></button>
    <button class="ex-cat" data-cat="functions" type="button" title="Define, call, compose. Parameters, return values, decomposition.">Functions <span class="ex-cat-n">17</span></button>
    <button class="ex-cat" data-cat="conditionals" type="button" title="Boolean expressions, if/elif/else, ordering of branches.">Booleans and Conditionals <span class="ex-cat-n">9</span></button>
    <button class="ex-cat" data-cat="bounded-loops" type="button" title="for-loops with range(); accumulators; loop variables.">Bounded Loops <span class="ex-cat-n">16</span></button>
    <button class="ex-cat" data-cat="unbounded-loops" type="button" title="while-loops, search until convergence, simulation.">Unbounded Loops <span class="ex-cat-n">6</span></button>
  </div>
  <div class="ex-tagbar" aria-label="Filter by tag">
    <button class="ex-tag-btn" data-tag="type" type="button">type <span class="ex-cat-n">44</span></button>
    <button class="ex-tag-btn" data-tag="calculation" type="button">calculation <span class="ex-cat-n">52</span></button>
    <button class="ex-tag-btn" data-tag="formula" type="button">formula <span class="ex-cat-n">4</span></button>
    <button class="ex-tag-btn" data-tag="word" type="button">word <span class="ex-cat-n">19</span></button>
    <button class="ex-tag-btn" data-tag="tracing" type="button">tracing <span class="ex-cat-n">17</span></button>
    <button class="ex-tag-btn" data-tag="code" type="button">code <span class="ex-cat-n">35</span></button>
    <button class="ex-tag-btn" data-tag="debugging" type="button">debugging <span class="ex-cat-n">1</span></button>
  </div>
</div>

<div class="ex-grid" id="ex-grid">
<article class="ex-card" data-cat="operators" data-tags="type calculation" data-id="001" data-search="determine the type of each number below. reproduce the table in a new text cell of your notebook and fill it with the corresponding type values. use the type() function in python to write a code cell that verifies whether your answers are correct. type calculation 001 operators and types"><header class="ex-card-header"><div class="ex-card-title"><span class="ex-num">Operators and types <span class="ex-num-n">#1</span></span><span class="ex-id">id #001</span></div><div class="ex-tags-row"><span class="ex-tag" data-tag="type">type</span><span class="ex-tag" data-tag="calculation">calculation</span></div></header><div class="ex-card-body"><p>Determine the type of each number below.
Reproduce the table in a new text cell of your notebook and fill it with the corresponding type values.
Use the type() function in Python to write a code cell that verifies whether your answers are correct.</p><table>  <thead><tr><th>Number</th><th>Type</th></tr></thead><tbody><tr><td>5</td><td>·</td></tr><tr><td>5.8</td><td>·</td></tr><tr><td>5.0</td><td>·</td></tr></tbody></table></div></article>
<article class="ex-card" data-cat="operators" data-tags="type calculation" data-id="002" data-search="determine the type of each number below. reproduce the table in a new text cell of your notebook and fill it with the corresponding type values. use the type() function in python to write a code cell that verifies whether your answers are correct. type calculation 002 operators and types"><header class="ex-card-header"><div class="ex-card-title"><span class="ex-num">Operators and types <span class="ex-num-n">#2</span></span><span class="ex-id">id #002</span></div><div class="ex-tags-row"><span class="ex-tag" data-tag="type">type</span><span class="ex-tag" data-tag="calculation">calculation</span></div></header><div class="ex-card-body"><p>Determine the type of each number below.
Reproduce the table in a new text cell of your notebook and fill it with the corresponding type values.
Use the type() function in Python to write a code cell that verifies whether your answers are correct.</p><table>  <thead><tr><th>Number</th><th>Type</th></tr></thead><tbody><tr><td>37.6</td><td>·</td></tr><tr><td>-4</td><td>·</td></tr><tr><td>-5.6</td><td>·</td></tr></tbody></table></div></article>
<article class="ex-card" data-cat="operators" data-tags="calculation" data-id="003" data-search="in a new code cell of your notebook, compute: 25 + 37 102 − 48 15 × 7 144 ÷ 12 72 93 calculation 003 operators and types"><header class="ex-card-header"><div class="ex-card-title"><span class="ex-num">Operators and types <span class="ex-num-n">#3</span></span><span class="ex-id">id #003</span></div><div class="ex-tags-row"><span class="ex-tag" data-tag="calculation">calculation</span></div></header><div class="ex-card-body"><p>In a new code cell of your notebook, compute:</p>
<p>25 + 37
102 − 48
15 × 7
144 ÷ 12
72
93</p></div></article>
<article class="ex-card" data-cat="operators" data-tags="calculation" data-id="004" data-search="in a new code cell of your notebook, compute in python the value of: 34 + 58 205 − 397 -18 × 9 180 ÷ 15 82 54 calculation 004 operators and types"><header class="ex-card-header"><div class="ex-card-title"><span class="ex-num">Operators and types <span class="ex-num-n">#4</span></span><span class="ex-id">id #004</span></div><div class="ex-tags-row"><span class="ex-tag" data-tag="calculation">calculation</span></div></header><div class="ex-card-body"><p>In a new code cell of your notebook, compute in Python the value of:</p>
<p>34 + 58
205 − 397
-18 × 9
180 ÷ 15
82
54</p></div></article>
<article class="ex-card" data-cat="operators" data-tags="formula calculation" data-id="005" data-search="in a new code cell of your notebook, compute the following formula: note: a formula image was provided in the original exercise formula calculation 005 operators and types"><header class="ex-card-header"><div class="ex-card-title"><span class="ex-num">Operators and types <span class="ex-num-n">#5</span></span><span class="ex-id">id #005</span></div><div class="ex-tags-row"><span class="ex-tag" data-tag="formula">formula</span><span class="ex-tag" data-tag="calculation">calculation</span></div></header><div class="ex-card-body"><p>In a new code cell of your notebook, compute the following formula:</p>
<p>Note: A formula image was provided in the original exercise</p></div></article>
<article class="ex-card" data-cat="operators" data-tags="calculation" data-id="006" data-search="in a new code cell of your notebook, answer the following questions: compute the quotient of the integer division of 458 by 12. compute the remainder when 458 is divided by 12. verify that: 458 = 12 × quotient + remainder. calculation 006 operators and types"><header class="ex-card-header"><div class="ex-card-title"><span class="ex-num">Operators and types <span class="ex-num-n">#6</span></span><span class="ex-id">id #006</span></div><div class="ex-tags-row"><span class="ex-tag" data-tag="calculation">calculation</span></div></header><div class="ex-card-body"><p>In a new code cell of your notebook, answer the following questions:</p>
<p>Compute the quotient of the integer division of 458 by 12.
Compute the remainder when 458 is divided by 12.
Verify that: 458 = 12 × quotient + remainder.</p></div></article>
<article class="ex-card" data-cat="operators" data-tags="calculation" data-id="007" data-search="in a new code cell of your notebook, answer the following questions: compute the quotient of the integer division of 765 by 53. compute the remainder when 765 is divided by 53. verify that: 765 = 53 × quotient + remainder. calculation 007 operators and types"><header class="ex-card-header"><div class="ex-card-title"><span class="ex-num">Operators and types <span class="ex-num-n">#7</span></span><span class="ex-id">id #007</span></div><div class="ex-tags-row"><span class="ex-tag" data-tag="calculation">calculation</span></div></header><div class="ex-card-body"><p>In a new code cell of your notebook, answer the following questions:</p>
<p>Compute the quotient of the integer division of 765 by 53.
Compute the remainder when 765 is divided by 53.
Verify that: 765 = 53 × quotient + remainder.</p></div></article>
<article class="ex-card" data-cat="operators" data-tags="calculation" data-id="008" data-search="in a new code cell of your notebook, answer the following questions: compute the quotient of the integer division of 512 by 17. compute the remainder when 512 is divided by 17. verify that: 512 = 17 × quotient + remainder. calculation 008 operators and types"><header class="ex-card-header"><div class="ex-card-title"><span class="ex-num">Operators and types <span class="ex-num-n">#8</span></span><span class="ex-id">id #008</span></div><div class="ex-tags-row"><span class="ex-tag" data-tag="calculation">calculation</span></div></header><div class="ex-card-body"><p>In a new code cell of your notebook, answer the following questions:</p>
<p>Compute the quotient of the integer division of 512 by 17.
Compute the remainder when 512 is divided by 17.
Verify that: 512 = 17 × quotient + remainder.</p></div></article>
<article class="ex-card" data-cat="operators" data-tags="word calculation" data-id="009" data-search="a gallery grid shows 28 photos per page. you have 1,145 photos. in a new code cell of your notebook, answer the questions below: how many full pages? how many photos on the last page? word calculation 009 operators and types"><header class="ex-card-header"><div class="ex-card-title"><span class="ex-num">Operators and types <span class="ex-num-n">#9</span></span><span class="ex-id">id #009</span></div><div class="ex-tags-row"><span class="ex-tag" data-tag="word">word</span><span class="ex-tag" data-tag="calculation">calculation</span></div></header><div class="ex-card-body"><p>A gallery grid shows 28 photos per page. You have 1,145 photos. In a new code cell of your notebook, answer the questions below:</p>
<p>How many full pages?
How many photos on the last page?</p></div></article>
<article class="ex-card" data-cat="operators" data-tags="word calculation" data-id="010" data-search="in a new code cell of your notebook, answer the following questions: 8345 seconds has passed since midnight. what time of day does that correspond to, in format hh:mm:ss? verify your answer by taking the time you found and converting it back into seconds since midnight to check that your result is correct. word calculation 010 operators and types"><header class="ex-card-header"><div class="ex-card-title"><span class="ex-num">Operators and types <span class="ex-num-n">#10</span></span><span class="ex-id">id #010</span></div><div class="ex-tags-row"><span class="ex-tag" data-tag="word">word</span><span class="ex-tag" data-tag="calculation">calculation</span></div></header><div class="ex-card-body"><p>In a new code cell of your notebook, answer the following questions:</p>
<p>8345 seconds has passed since midnight. What time of day does that correspond to, in format HH:mm:ss?
Verify your answer by taking the time you found and converting it back into seconds since midnight to check that your result is correct.</p></div></article>
<article class="ex-card" data-cat="operators" data-tags="word calculation" data-id="011" data-search="in a new code cell of your notebook, answer the following questions: 7384 seconds has passed since midnight. what time of day does that correspond to, in format hh:mm:ss? verify your answer by taking the time you found and converting it back into seconds since midnight to check that your result is correct. word calculation 011 operators and types"><header class="ex-card-header"><div class="ex-card-title"><span class="ex-num">Operators and types <span class="ex-num-n">#11</span></span><span class="ex-id">id #011</span></div><div class="ex-tags-row"><span class="ex-tag" data-tag="word">word</span><span class="ex-tag" data-tag="calculation">calculation</span></div></header><div class="ex-card-body"><p>In a new code cell of your notebook, answer the following questions:</p>
<p>7384 seconds has passed since midnight. What time of day does that correspond to, in format HH:mm:ss?
Verify your answer by taking the time you found and converting it back into seconds since midnight to check that your result is correct.</p></div></article>
<article class="ex-card" data-cat="operators" data-tags="word calculation" data-id="012" data-search="the year has 365 days. in a new code cell of your notebook, answer the following questions: how many full weeks are there? how many days are left over? word calculation 012 operators and types"><header class="ex-card-header"><div class="ex-card-title"><span class="ex-num">Operators and types <span class="ex-num-n">#12</span></span><span class="ex-id">id #012</span></div><div class="ex-tags-row"><span class="ex-tag" data-tag="word">word</span><span class="ex-tag" data-tag="calculation">calculation</span></div></header><div class="ex-card-body"><p>The year has 365 days. In a new code cell of your notebook, answer the following questions:</p>
<p>How many full weeks are there?
How many days are left over?</p></div></article>
<article class="ex-card" data-cat="operators" data-tags="calculation" data-id="013" data-search="in a new code cell of your notebook, answer the following questions: is 211 a divisor of 7,654,236? is 1,001 a divisor of 123,456,333? is 997 a divisor of 987,654,321? is 37 a divisor of 111,111,111? calculation 013 operators and types"><header class="ex-card-header"><div class="ex-card-title"><span class="ex-num">Operators and types <span class="ex-num-n">#13</span></span><span class="ex-id">id #013</span></div><div class="ex-tags-row"><span class="ex-tag" data-tag="calculation">calculation</span></div></header><div class="ex-card-body"><p>In a new code cell of your notebook, answer the following questions:</p>
<p>Is 211 a divisor of 7,654,236?
Is 1,001 a divisor of 123,456,333?
Is 997 a divisor of 987,654,321?
Is 37 a divisor of 111,111,111?</p></div></article>
<article class="ex-card" data-cat="operators" data-tags="calculation" data-id="014" data-search="in a new code cell of your notebook, answer the following questions: is 211 a divisor of 7,654,236? is 1,001 a divisor of 123,456,333? is 997 a divisor of 987,654,321? is 37 a divisor of 111,111,111? calculation 014 operators and types"><header class="ex-card-header"><div class="ex-card-title"><span class="ex-num">Operators and types <span class="ex-num-n">#14</span></span><span class="ex-id">id #014</span></div><div class="ex-tags-row"><span class="ex-tag" data-tag="calculation">calculation</span></div></header><div class="ex-card-body"><p>In a new code cell of your notebook, answer the following questions:</p>
<p>Is 211 a divisor of 7,654,236?
Is 1,001 a divisor of 123,456,333?
Is 997 a divisor of 987,654,321?
Is 37 a divisor of 111,111,111?</p></div></article>
<article class="ex-card" data-cat="variables" data-tags="tracing type" data-id="100" data-search="we run the following python script: var = 3 var = var + 5 var = 2 * var + 1 var = 1 - var reproduce in markdown and complete the table below, showing the value contained in the variable var after executing each line of the script. indicate the type of this variable – integer, floating-point number, or string. tracing type 100 variables and assignment"><header class="ex-card-header"><div class="ex-card-title"><span class="ex-num">Variables and Assignment <span class="ex-num-n">#1</span></span><span class="ex-id">id #100</span></div><div class="ex-tags-row"><span class="ex-tag" data-tag="tracing">tracing</span><span class="ex-tag" data-tag="type">type</span></div></header><div class="ex-card-body"><p>We run the following Python script:</p>
<p>var = 3
var = var + 5
var = 2 * var + 1
var = 1 - var
Reproduce in markdown and complete the table below, showing the value contained in the variable var after executing each line of the script.
Indicate the type of this variable – integer, floating-point number, or string.</p><table>  <thead><tr><th>Step</th><th>Line</th><th>What happens</th><th>var</th></tr></thead><tbody><tr><td>1</td><td>·</td><td>·</td><td>·</td></tr><tr><td>2</td><td>·</td><td>·</td><td>·</td></tr><tr><td>3</td><td>·</td><td>·</td><td>·</td></tr><tr><td>4</td><td>·</td><td>·</td><td>·</td></tr></tbody></table><pre><code class="language-python">var = 3
var = var + 5
var = 2 * var + 1
var = 1 - var</code></pre></div></article>
<article class="ex-card" data-cat="variables" data-tags="tracing type" data-id="101" data-search="we run the following python script: a = 2 a = a * a a = a * a a = a * a reproduce in markdown and complete the table below, showing the value contained in the variable a after executing each line of the script. indicate the type of this variable – integer, floating-point number, or string. how could we have obtained the same result directly in line 2 (in a single instruction) without repeating the operations? tracing type 101 variables and assignment"><header class="ex-card-header"><div class="ex-card-title"><span class="ex-num">Variables and Assignment <span class="ex-num-n">#2</span></span><span class="ex-id">id #101</span></div><div class="ex-tags-row"><span class="ex-tag" data-tag="tracing">tracing</span><span class="ex-tag" data-tag="type">type</span></div></header><div class="ex-card-body"><p>We run the following Python script:</p>
<p>a = 2
a = a * a
a = a * a
a = a * a
Reproduce in markdown and complete the table below, showing the value contained in the variable a after executing each line of the script.
Indicate the type of this variable – integer, floating-point number, or string. How could we have obtained the same result directly in line 2 (in a single instruction) without repeating the operations?</p><table>  <thead><tr><th>Step</th><th>Line</th><th>What happens</th><th>a</th></tr></thead><tbody><tr><td>1</td><td>·</td><td>·</td><td>·</td></tr><tr><td>2</td><td>·</td><td>·</td><td>·</td></tr><tr><td>3</td><td>·</td><td>·</td><td>·</td></tr><tr><td>4</td><td>·</td><td>·</td><td>·</td></tr></tbody></table><pre><code class="language-python">a = 2
a = a * a
a = a * a
a = a * a</code></pre></div></article>
<article class="ex-card" data-cat="variables" data-tags="tracing type" data-id="102" data-search="in the box below, several variables have been defined. a = 5.2 b = &quot;hello&quot; c = 6 d = 13 // 6 e = &quot;choose an integer number&quot; f = a + c g = c - 10 h = (26 + 4*2 - (12 + 6*3)) / 2 reproduce the following table in markdown and give for each variable its value, and its type. reproduce the code above. use print() and type() to check your answers. tracing type 102 variables and assignment"><header class="ex-card-header"><div class="ex-card-title"><span class="ex-num">Variables and Assignment <span class="ex-num-n">#3</span></span><span class="ex-id">id #102</span></div><div class="ex-tags-row"><span class="ex-tag" data-tag="tracing">tracing</span><span class="ex-tag" data-tag="type">type</span></div></header><div class="ex-card-body"><p>In the box below, several variables have been defined.</p>
<p>A = 5.2
B = "Hello"
C = 6
D = 13 // 6 
E = "Choose an integer number"
F = A + C
G = C - 10
H = (26 + 4<em>2 - (12 + 6</em>3)) / 2
Reproduce the following table in markdown and give for each variable its value, and its type.
Reproduce the code above. Use print() and type() to check your answers.</p><table>  <thead><tr><th>Name</th><th>Value</th><th>Type</th></tr></thead><tbody><tr><td>A</td><td>·</td><td>·</td></tr><tr><td>B</td><td>·</td><td>·</td></tr><tr><td>C</td><td>·</td><td>·</td></tr><tr><td>D</td><td>·</td><td>·</td></tr><tr><td>E</td><td>·</td><td>·</td></tr><tr><td>F</td><td>·</td><td>·</td></tr><tr><td>G</td><td>·</td><td>·</td></tr><tr><td>H</td><td>·</td><td>·</td></tr></tbody></table><pre><code class="language-python">A = 5.2
B = &quot;Hello&quot;
C = 6
D = 13 // 6 
E = &quot;Choose an integer number&quot;
F = A + C
G = C - 10
H = (26 + 4*2 - (12 + 6*3)) / 2</code></pre></div></article>
<article class="ex-card" data-cat="variables" data-tags="tracing type" data-id="103" data-search="in the box below, several variables have been defined. a = float(&quot;6&quot;) / 4 b = 25 // (2 + 3) c = 7 % 3 * 2 d = (2.0 + 3) * 2 - 5 / 2 e = &quot;0&quot; * 3 + str(2 ** 3) f = int(&quot;12&quot; + &quot;3&quot;) g = -3 ** 2 h = g - 5.0 reproduce the following table in markdown and give for each variable its value, and its type. reproduce the code above. use print() and type() to check your answers. tracing type 103 variables and assignment"><header class="ex-card-header"><div class="ex-card-title"><span class="ex-num">Variables and Assignment <span class="ex-num-n">#4</span></span><span class="ex-id">id #103</span></div><div class="ex-tags-row"><span class="ex-tag" data-tag="tracing">tracing</span><span class="ex-tag" data-tag="type">type</span></div></header><div class="ex-card-body"><p>In the box below, several variables have been defined.</p>
<p>A = float("6") / 4
B = 25 // (2 + 3)
C = 7 % 3 * 2
D = (2.0 + 3) * 2 - 5 / 2
E = "0" * 3 + str(2 ** 3)
F = int("12" + "3")
G = -3 ** 2
H = G - 5.0
Reproduce the following table in markdown and give for each variable its value, and its type.
Reproduce the code above. Use print() and type() to check your answers.</p><table>  <thead><tr><th>Name</th><th>Value</th><th>Type</th></tr></thead><tbody><tr><td>A</td><td>·</td><td>·</td></tr><tr><td>B</td><td>·</td><td>·</td></tr><tr><td>C</td><td>·</td><td>·</td></tr><tr><td>D</td><td>·</td><td>·</td></tr><tr><td>E</td><td>·</td><td>·</td></tr><tr><td>F</td><td>·</td><td>·</td></tr><tr><td>G</td><td>·</td><td>·</td></tr><tr><td>H</td><td>·</td><td>·</td></tr></tbody></table><pre><code class="language-python">A = float(&quot;6&quot;) / 4
B = 25 // (2 + 3)
C = 7 % 3 * 2
D = (2.0 + 3) * 2 - 5 / 2
E = &quot;0&quot; * 3 + str(2 ** 3)
F = int(&quot;12&quot; + &quot;3&quot;)
G = -3 ** 2
H = G - 5.0</code></pre></div></article>
<article class="ex-card" data-cat="variables" data-tags="debugging tracing" data-id="104" data-search="we consider the following python script: number = 0.2 number = number + 0.1 conjecture what value the variable number will have after executing the script. write and run the script, and use print(number) to display the final result. describe what you observe. in python, calculations with floating-point numbers are not always exact, because python uses approximations to perform these calculations. debugging tracing 104 variables and assignment"><header class="ex-card-header"><div class="ex-card-title"><span class="ex-num">Variables and Assignment <span class="ex-num-n">#5</span></span><span class="ex-id">id #104</span></div><div class="ex-tags-row"><span class="ex-tag" data-tag="debugging">debugging</span><span class="ex-tag" data-tag="tracing">tracing</span></div></header><div class="ex-card-body"><p>We consider the following Python script:</p>
<p>number = 0.2
number = number + 0.1
Conjecture what value the variable number will have after executing the script.
Write and run the script, and use print(number) to display the final result.
Describe what you observe.</p>
<p>In Python, calculations with floating-point numbers are not always exact, because Python uses approximations to perform these calculations.</p><pre><code class="language-python">number = 0.2
number = number + 0.1</code></pre></div></article>
<article class="ex-card" data-cat="variables" data-tags="code" data-id="105" data-search="we want to write a code that swaps the content of two variables, no matter what values they contain. a = 5 b = 2 # your code here print(a) # should be 2 print(b) # should be 5 copy the code above and replace the comment with the instructions needed to exchange the content of a and b. change the first two lines so that: a = 4 and b = 3 run your code again and verify that after execution: a displays 3 and b displays 4 iterate until your code works, whatever the value of a and b code 105 variables and assignment"><header class="ex-card-header"><div class="ex-card-title"><span class="ex-num">Variables and Assignment <span class="ex-num-n">#6</span></span><span class="ex-id">id #105</span></div><div class="ex-tags-row"><span class="ex-tag" data-tag="code">code</span></div></header><div class="ex-card-body"><p>We want to write a code that swaps the content of two variables, no matter what values they contain.</p>
<p>a = 5
b = 2</p>
<h1>Your code here</h1>
<p>print(a) # should be 2
print(b) # should be 5
Copy the code above and replace the comment with the instructions needed to exchange the content of a and b.
Change the first two lines so that: a = 4 and b = 3
Run your code again and verify that after execution: a displays 3 and b displays 4
Iterate until your code works, whatever the value of a and b</p><pre><code class="language-python">a = 5
b = 2
# Your code here
print(a) # should be 2
print(b) # should be 5</code></pre></div></article>
<article class="ex-card" data-cat="variables" data-tags="word code" data-id="106" data-search="we consider a rectangular parallelepiped abcdefgh such that ab=l, bc=l, and ae=h. define the 3 variables l, l and h and give them initial values write a code that calculates and displays the volume of this rectangular box as well as its lateral surface area, given the values of l, l and h test your code with a few values l, l, h for which it&#x27;s easy to predict the result. word code 106 variables and assignment"><header class="ex-card-header"><div class="ex-card-title"><span class="ex-num">Variables and Assignment <span class="ex-num-n">#7</span></span><span class="ex-id">id #106</span></div><div class="ex-tags-row"><span class="ex-tag" data-tag="word">word</span><span class="ex-tag" data-tag="code">code</span></div></header><div class="ex-card-body"><p>We consider a rectangular parallelepiped ABCDEFGH such that AB=L, BC=l, and AE=h.</p>
<p>Define the 3 variables L, l and h and give them initial values
Write a code that calculates and displays the volume of this rectangular box as well as its lateral surface area, given the values of L, l and h
Test your code with a few values L, l, h for which it's easy to predict the result.</p></div></article>
<article class="ex-card" data-cat="variables" data-tags="code" data-id="107" data-search="in each case, write the result of those 2 codes length = 5 width = 10 length * width from math import pi radius = 3 pi * radius ** 2 code 107 variables and assignment"><header class="ex-card-header"><div class="ex-card-title"><span class="ex-num">Variables and Assignment <span class="ex-num-n">#8</span></span><span class="ex-id">id #107</span></div><div class="ex-tags-row"><span class="ex-tag" data-tag="code">code</span></div></header><div class="ex-card-body"><p>In each case, write the result of those 2 codes</p>
<p>length = 5
width = 10
length * width
from math import pi
radius = 3
pi * radius ** 2</p><pre><code class="language-python">length = 5
width = 10
length * width</code></pre><pre><code class="language-python">from math import pi
radius = 3
pi * radius ** 2</code></pre></div></article>
<article class="ex-card" data-cat="variables" data-tags="code" data-id="108" data-search="what is the value of the variable energy? mass = 50 speed = 12 energy = 0.5 * mass * speed ** 2 code 108 variables and assignment"><header class="ex-card-header"><div class="ex-card-title"><span class="ex-num">Variables and Assignment <span class="ex-num-n">#9</span></span><span class="ex-id">id #108</span></div><div class="ex-tags-row"><span class="ex-tag" data-tag="code">code</span></div></header><div class="ex-card-body"><p>What is the value of the variable energy?</p>
<p>mass = 50
speed = 12
energy = 0.5 * mass * speed ** 2</p><pre><code class="language-python">mass = 50
speed = 12
energy = 0.5 * mass * speed ** 2</code></pre></div></article>
<article class="ex-card" data-cat="variables" data-tags="word code" data-id="109" data-search="the monthly rent for an apartment is $500 in 2018. it increases by 5% in 2019. write the following instructions: rent_in_dollars = 500 increase_rate = 0.05 the tenant wants to calculate the amount of the increase and the new rent price in 2019. combine the input variables in a code cell to compute those information and assign them respectively to two variables called raise_in_dollars and new_price_in_dollars, then complete the instructions in python and display the result. word code 109 variables and assignment"><header class="ex-card-header"><div class="ex-card-title"><span class="ex-num">Variables and Assignment <span class="ex-num-n">#10</span></span><span class="ex-id">id #109</span></div><div class="ex-tags-row"><span class="ex-tag" data-tag="word">word</span><span class="ex-tag" data-tag="code">code</span></div></header><div class="ex-card-body"><p>The monthly rent for an apartment is $500 in 2018. It increases by 5% in 2019.</p>
<p>Write the following instructions:</p>
<p>rent_in_dollars = 500
increase_rate = 0.05
The tenant wants to calculate the amount of the increase and the new rent price in 2019. Combine the input variables in a code cell to compute those information and assign them respectively to two variables called raise_in_dollars and new_price_in_dollars, then complete the instructions in Python and display the result.</p><pre><code class="language-python">rent_in_dollars = 500
increase_rate = 0.05</code></pre></div></article>
<article class="ex-card" data-cat="variables" data-tags="code" data-id="110" data-search="what result is displayed when you type the following instructions in a code cell? from math import sqrt a = sqrt(35) + 1 b = (sqrt(35) + 1) / 34 code 110 variables and assignment"><header class="ex-card-header"><div class="ex-card-title"><span class="ex-num">Variables and Assignment <span class="ex-num-n">#11</span></span><span class="ex-id">id #110</span></div><div class="ex-tags-row"><span class="ex-tag" data-tag="code">code</span></div></header><div class="ex-card-body"><p>What result is displayed when you type the following instructions in a code cell?</p>
<p>from math import sqrt
a = sqrt(35) + 1
b = (sqrt(35) + 1) / 34</p><pre><code class="language-python">from math import sqrt
a = sqrt(35) + 1
b = (sqrt(35) + 1) / 34</code></pre></div></article>
<article class="ex-card" data-cat="variables" data-tags="code" data-id="111" data-search="type the following instructions in a code cell, then write the displayed result. a, b = 5, 9 a + b explain what the instruction a, b = 5, 9 does code 111 variables and assignment"><header class="ex-card-header"><div class="ex-card-title"><span class="ex-num">Variables and Assignment <span class="ex-num-n">#12</span></span><span class="ex-id">id #111</span></div><div class="ex-tags-row"><span class="ex-tag" data-tag="code">code</span></div></header><div class="ex-card-body"><p>Type the following instructions in a code cell, then write the displayed result.
a, b = 5, 9
a + b
Explain what the instruction a, b = 5, 9 does</p><pre><code class="language-python">a, b = 5, 9
a + b</code></pre></div></article>
<article class="ex-card" data-cat="variables" data-tags="code" data-id="112" data-search="type the following instructions in a code cell: a, b = 22, 47 a, b = b, a what values are assigned to the variables a and b in the first instruction? comment on the instruction a, b = b, a code 112 variables and assignment"><header class="ex-card-header"><div class="ex-card-title"><span class="ex-num">Variables and Assignment <span class="ex-num-n">#13</span></span><span class="ex-id">id #112</span></div><div class="ex-tags-row"><span class="ex-tag" data-tag="code">code</span></div></header><div class="ex-card-body"><p>Type the following instructions in a code cell:</p>
<p>a, b = 22, 47
a, b = b, a
What values are assigned to the variables a and b in the first instruction?
Comment on the instruction a, b = b, a</p><pre><code class="language-python">a, b = 22, 47
a, b = b, a</code></pre></div></article>
<article class="ex-card" data-cat="variables" data-tags="formula code" data-id="113" data-search="type the following instructions in a code cell: x = 4 x = x + 6 x = x ** 2 print(x) what is the value of the variable displayed by the last instruction? write in a code cell a two-line script that computes and displays in a single instruction the value from the previous step. formula code 113 variables and assignment"><header class="ex-card-header"><div class="ex-card-title"><span class="ex-num">Variables and Assignment <span class="ex-num-n">#14</span></span><span class="ex-id">id #113</span></div><div class="ex-tags-row"><span class="ex-tag" data-tag="formula">formula</span><span class="ex-tag" data-tag="code">code</span></div></header><div class="ex-card-body"><p>Type the following instructions in a code cell:</p>
<p>x = 4
x = x + 6
x = x ** 2
print(x)
What is the value of the variable displayed by the last instruction?
Write in a code cell a two-line script that computes and displays in a single instruction the value from the previous step.</p><pre><code class="language-python">x = 4
x = x + 6
x = x ** 2
print(x)</code></pre></div></article>
<article class="ex-card" data-cat="variables" data-tags="code" data-id="114" data-search="copy the following instructions into a code cell and write the value of the variable compteur displayed in each case: count = 0 count = count + 1 print(count) count = 0 count += 1 print(count) what can you say about the two instructions count = count + 1 and count += 1 code 114 variables and assignment"><header class="ex-card-header"><div class="ex-card-title"><span class="ex-num">Variables and Assignment <span class="ex-num-n">#15</span></span><span class="ex-id">id #114</span></div><div class="ex-tags-row"><span class="ex-tag" data-tag="code">code</span></div></header><div class="ex-card-body"><p>Copy the following instructions into a code cell and write the value of the variable compteur displayed in each case:</p>
<p>count = 0
count = count + 1
print(count)
count = 0
count += 1
print(count)</p>
<p>What can you say about the two instructions count = count + 1 and count += 1</p><pre><code class="language-python">count = 0
count = count + 1
print(count)</code></pre><pre><code class="language-python">count = 0
count += 1
print(count)</code></pre></div></article>
<article class="ex-card" data-cat="variables" data-tags="word code" data-id="115" data-search="in 2017, about 94% of the french population owned a mobile phone (source: credoc). the french population was estimated at 66 990 826 inhabitants in 2017 (source: insee). in a code cell, calculate the number of people in france who owned a mobile phone in 2017. word code 115 variables and assignment"><header class="ex-card-header"><div class="ex-card-title"><span class="ex-num">Variables and Assignment <span class="ex-num-n">#16</span></span><span class="ex-id">id #115</span></div><div class="ex-tags-row"><span class="ex-tag" data-tag="word">word</span><span class="ex-tag" data-tag="code">code</span></div></header><div class="ex-card-body"><p>In 2017, about 94% of the French population owned a mobile phone (Source: CREDOC).</p>
<p>The French population was estimated at 66 990 826 inhabitants in 2017 (Source: INSEE).</p>
<p>In a code cell, calculate the number of people in France who owned a mobile phone in 2017.</p></div></article>
<article class="ex-card" data-cat="variables" data-tags="code" data-id="116" data-search="assign values 5, 12.3 and 25 to the 3 variables a, b and c then determine in a code cell the result of 2a - 3(b - √c) code 116 variables and assignment"><header class="ex-card-header"><div class="ex-card-title"><span class="ex-num">Variables and Assignment <span class="ex-num-n">#17</span></span><span class="ex-id">id #116</span></div><div class="ex-tags-row"><span class="ex-tag" data-tag="code">code</span></div></header><div class="ex-card-body"><p>Assign values 5, 12.3 and 25 to the 3 variables a, b and c then determine in a code cell the result of 2a - 3(b - √c)</p></div></article>
<article class="ex-card" data-cat="variables" data-tags="code" data-id="117" data-search="assign the value 3 to a variable called x, then determine in a code cell the result of 2x³ – 3x² + 4x – 1 code 117 variables and assignment"><header class="ex-card-header"><div class="ex-card-title"><span class="ex-num">Variables and Assignment <span class="ex-num-n">#18</span></span><span class="ex-id">id #117</span></div><div class="ex-tags-row"><span class="ex-tag" data-tag="code">code</span></div></header><div class="ex-card-body"><p>Assign the value 3 to a variable called x, then determine in a code cell the result of 2x³ – 3x² + 4x – 1</p></div></article>
<article class="ex-card" data-cat="variables" data-tags="word code" data-id="118" data-search="the moon has a radius of about 1737 km. assign this value to a variable called radius_km. what instructions should you type in a code cell to determine the moon’s volume? (you will import the number π by writing from math import pi) what is the volume of the moon? word code 118 variables and assignment"><header class="ex-card-header"><div class="ex-card-title"><span class="ex-num">Variables and Assignment <span class="ex-num-n">#19</span></span><span class="ex-id">id #118</span></div><div class="ex-tags-row"><span class="ex-tag" data-tag="word">word</span><span class="ex-tag" data-tag="code">code</span></div></header><div class="ex-card-body"><p>The Moon has a radius of about 1737 km. Assign this value to a variable called radius_km.</p>
<p>What instructions should you type in a code cell to determine the Moon’s volume? (You will import the number π by writing from math import pi)
What is the volume of the Moon?</p></div></article>
<article class="ex-card" data-cat="variables" data-tags="formula" data-id="119" data-search="for each code, write the mathematical expression that represents the final value of the variable. consider the order of operations carefully! x = 10 x = x + 5 x = x * 2 value = 50 value = value * 3 value = value - 25 value = value / 5 amount = 64 amount = amount / 4 amount = amount ** 2 amount = amount - 100 amount = amount * 12 amount = amount + 3 formula 119 variables and assignment"><header class="ex-card-header"><div class="ex-card-title"><span class="ex-num">Variables and Assignment <span class="ex-num-n">#20</span></span><span class="ex-id">id #119</span></div><div class="ex-tags-row"><span class="ex-tag" data-tag="formula">formula</span></div></header><div class="ex-card-body"><p>For each code, write the mathematical expression that represents the final value of the variable. Consider the order of operations carefully!</p>
<p>x = 10
x = x + 5
x = x * 2
value = 50
value = value * 3
value = value - 25
value = value / 5
amount = 64
amount = amount / 4
amount = amount ** 2
amount = amount - 100
amount = amount * 12
amount = amount + 3</p><pre><code class="language-python">x = 10
x = x + 5
x = x * 2</code></pre><pre><code class="language-python">value = 50
value = value * 3
value = value - 25
value = value / 5</code></pre><pre><code class="language-python">amount = 64
amount = amount / 4
amount = amount ** 2
amount = amount - 100
amount = amount * 12
amount = amount + 3</code></pre></div></article>
<article class="ex-card" data-cat="variables" data-tags="tracing" data-id="120" data-search="trace the following code. samples = 47 batches = samples // 10 leftover = samples % 10 samples = samples + 3 new_batches = samples // 10 print(samples, batches, leftover, new_batches) write the code and run it to verify your results tracing 120 variables and assignment"><header class="ex-card-header"><div class="ex-card-title"><span class="ex-num">Variables and Assignment <span class="ex-num-n">#21</span></span><span class="ex-id">id #120</span></div><div class="ex-tags-row"><span class="ex-tag" data-tag="tracing">tracing</span></div></header><div class="ex-card-body"><p>Trace the following code.
samples = 47
batches = samples // 10
leftover = samples % 10
samples = samples + 3
new_batches = samples // 10
print(samples, batches, leftover, new_batches)
Write the code and run it to verify your results</p><pre><code class="language-python">samples = 47
batches = samples // 10
leftover = samples % 10
samples = samples + 3
new_batches = samples // 10
print(samples, batches, leftover, new_batches)</code></pre></div></article>
<article class="ex-card" data-cat="variables" data-tags="tracing" data-id="121" data-search="trace the following code. reading1 = 18 reading2 = 24 average = (reading1 + reading2) / 2 reading1 = reading1 ** 2 reading2 = reading2 / 2 new_sum = reading1 + reading2 print(reading1, reading2, average, new_sum) write the code and run it to verify your results tracing 121 variables and assignment"><header class="ex-card-header"><div class="ex-card-title"><span class="ex-num">Variables and Assignment <span class="ex-num-n">#22</span></span><span class="ex-id">id #121</span></div><div class="ex-tags-row"><span class="ex-tag" data-tag="tracing">tracing</span></div></header><div class="ex-card-body"><p>Trace the following code.
reading1 = 18
reading2 = 24
average = (reading1 + reading2) / 2
reading1 = reading1 ** 2
reading2 = reading2 / 2
new_sum = reading1 + reading2
print(reading1, reading2, average, new_sum)
Write the code and run it to verify your results</p><pre><code class="language-python">reading1 = 18
reading2 = 24
average = (reading1 + reading2) / 2
reading1 = reading1 ** 2
reading2 = reading2 / 2
new_sum = reading1 + reading2
print(reading1, reading2, average, new_sum)</code></pre></div></article>
<article class="ex-card" data-cat="variables" data-tags="tracing" data-id="122" data-search="trace the following code. base = 2 exponent = 5 result = base ** exponent base = base + 1 new_result = base ** exponent difference = new_result - result difference = difference / result * 100 print(base, exponent, result, new_result, difference) write the code and run it to verify your results tracing 122 variables and assignment"><header class="ex-card-header"><div class="ex-card-title"><span class="ex-num">Variables and Assignment <span class="ex-num-n">#23</span></span><span class="ex-id">id #122</span></div><div class="ex-tags-row"><span class="ex-tag" data-tag="tracing">tracing</span></div></header><div class="ex-card-body"><p>Trace the following code.
base = 2
exponent = 5
result = base ** exponent
base = base + 1
new_result = base ** exponent
difference = new_result - result
difference = difference / result * 100
print(base, exponent, result, new_result, difference)
Write the code and run it to verify your results</p><pre><code class="language-python">base = 2
exponent = 5
result = base ** exponent
base = base + 1
new_result = base ** exponent
difference = new_result - result
difference = difference / result * 100
print(base, exponent, result, new_result, difference)</code></pre></div></article>
<article class="ex-card" data-cat="variables" data-tags="word code" data-id="123" data-search="a rectangle has a length of 8 m and a width of 5 m. compute its area and perimeter using variables. change the values of length and width to see how quickly your code adapt to new values word code 123 variables and assignment"><header class="ex-card-header"><div class="ex-card-title"><span class="ex-num">Variables and Assignment <span class="ex-num-n">#24</span></span><span class="ex-id">id #123</span></div><div class="ex-tags-row"><span class="ex-tag" data-tag="word">word</span><span class="ex-tag" data-tag="code">code</span></div></header><div class="ex-card-body"><p>A rectangle has a length of 8 m and a width of 5 m. Compute its area and perimeter using variables.</p>
<p>Change the values of length and width to see how quickly your code adapt to new values</p></div></article>
<article class="ex-card" data-cat="variables" data-tags="word code" data-id="124" data-search="you&#x27;re ordering pizzas for a party. each pizza costs $12.50 and you need 8 pizzas. there&#x27;s also a $5 delivery fee. build the code to compute the total cost. word code 124 variables and assignment"><header class="ex-card-header"><div class="ex-card-title"><span class="ex-num">Variables and Assignment <span class="ex-num-n">#25</span></span><span class="ex-id">id #124</span></div><div class="ex-tags-row"><span class="ex-tag" data-tag="word">word</span><span class="ex-tag" data-tag="code">code</span></div></header><div class="ex-card-body"><p>You're ordering pizzas for a party. Each pizza costs $12.50 and you need 8 pizzas.</p>
<p>There's also a $5 delivery fee. Build the code to compute the total cost.</p></div></article>
<article class="ex-card" data-cat="variables" data-tags="word code" data-id="125" data-search="you save $15 per week. build the code to compute how many weeks will it take to save $450 for a new gaming console. word code 125 variables and assignment"><header class="ex-card-header"><div class="ex-card-title"><span class="ex-num">Variables and Assignment <span class="ex-num-n">#26</span></span><span class="ex-id">id #125</span></div><div class="ex-tags-row"><span class="ex-tag" data-tag="word">word</span><span class="ex-tag" data-tag="code">code</span></div></header><div class="ex-card-body"><p>You save $15 per week. Build the code to compute how many weeks will it take to save $450 for a new gaming console.</p></div></article>
<article class="ex-card" data-cat="variables" data-tags="word code" data-id="126" data-search="a swimming pool is 25 meters long, 10 meters wide, and 2 meters deep. build the code to calculate the volume of the pool. word code 126 variables and assignment"><header class="ex-card-header"><div class="ex-card-title"><span class="ex-num">Variables and Assignment <span class="ex-num-n">#27</span></span><span class="ex-id">id #126</span></div><div class="ex-tags-row"><span class="ex-tag" data-tag="word">word</span><span class="ex-tag" data-tag="code">code</span></div></header><div class="ex-card-body"><p>A swimming pool is 25 meters long, 10 meters wide, and 2 meters deep. Build the code to calculate the volume of the pool.</p></div></article>
<article class="ex-card" data-cat="variables" data-tags="word code" data-id="127" data-search="a runner completes 12 laps around a track. each lap is 400 meters. build the code to compute how many kilometers they run. word code 127 variables and assignment"><header class="ex-card-header"><div class="ex-card-title"><span class="ex-num">Variables and Assignment <span class="ex-num-n">#28</span></span><span class="ex-id">id #127</span></div><div class="ex-tags-row"><span class="ex-tag" data-tag="word">word</span><span class="ex-tag" data-tag="code">code</span></div></header><div class="ex-card-body"><p>A runner completes 12 laps around a track. Each lap is 400 meters. Build the code to compute how many kilometers they run.</p></div></article>
<article class="ex-card" data-cat="variables" data-tags="word code" data-id="128" data-search="your phone battery is at 85% and drains at 8% per hour. how many hours until it reaches 20% (when you need to charge it)? word code 128 variables and assignment"><header class="ex-card-header"><div class="ex-card-title"><span class="ex-num">Variables and Assignment <span class="ex-num-n">#29</span></span><span class="ex-id">id #128</span></div><div class="ex-tags-row"><span class="ex-tag" data-tag="word">word</span><span class="ex-tag" data-tag="code">code</span></div></header><div class="ex-card-body"><p>Your phone battery is at 85% and drains at 8% per hour. How many hours until it reaches 20% (when you need to charge it)?</p></div></article>
<article class="ex-card" data-cat="variables" data-tags="word code" data-id="129" data-search="a student gets scores: 14, 9, 16, 18, 11 (out of 20). build the code to compute compute : the average grade the percentage this represents out of 20 (on 100%) word code 129 variables and assignment"><header class="ex-card-header"><div class="ex-card-title"><span class="ex-num">Variables and Assignment <span class="ex-num-n">#30</span></span><span class="ex-id">id #129</span></div><div class="ex-tags-row"><span class="ex-tag" data-tag="word">word</span><span class="ex-tag" data-tag="code">code</span></div></header><div class="ex-card-body"><p>A student gets scores: 14, 9, 16, 18, 11 (out of 20). Build the code to compute compute :</p>
<p>the average grade
the percentage this represents out of 20 (on 100%)</p></div></article>
<article class="ex-card" data-cat="variables" data-tags="formula" data-id="130" data-search="for each code, write the mathematical expression that represents the final value of the variable. consider the order of operations carefully! a = 8 a = a - 3 a = a * 5 b = 12 b = b / 3 b = b + 7 b = b ** 2 c = 40 c = c // 6 c = c * 8 c = c - 10 d = 15 d = d + 5 d = d * 2 d = d - 6 d = d / 7 e = 5 e = e ** 3 e = e - 20 e = e // 2 e = e + 4 formula 130 variables and assignment"><header class="ex-card-header"><div class="ex-card-title"><span class="ex-num">Variables and Assignment <span class="ex-num-n">#31</span></span><span class="ex-id">id #130</span></div><div class="ex-tags-row"><span class="ex-tag" data-tag="formula">formula</span></div></header><div class="ex-card-body"><p>For each code, write the mathematical expression that represents the final value of the variable. Consider the order of operations carefully!</p>
<p>a = 8
a = a - 3
a = a * 5
b = 12
b = b / 3
b = b + 7
b = b ** 2
c = 40
c = c // 6
c = c * 8
c = c - 10
d = 15
d = d + 5
d = d * 2
d = d - 6
d = d / 7
e = 5
e = e ** 3
e = e - 20
e = e // 2
e = e + 4</p><pre><code class="language-python">a = 8
a = a - 3
a = a * 5</code></pre><pre><code class="language-python">b = 12
b = b / 3
b = b + 7
b = b ** 2</code></pre><pre><code class="language-python">c = 40
c = c // 6
c = c * 8
c = c - 10</code></pre><pre><code class="language-python">d = 15
d = d + 5
d = d * 2
d = d - 6
d = d / 7</code></pre><pre><code class="language-python">e = 5
e = e ** 3
e = e - 20
e = e // 2
e = e + 4</code></pre></div></article>
<article class="ex-card" data-cat="variables" data-tags="tracing" data-id="131" data-search="build a tracing table of the following code. balance_in_dollars = 25 snack_price_in_dollars = 4 drink_price_in_dollars = 3 balance_in_dollars = balance_in_dollars - 2 * snack_price_in_dollars balance_in_dollars = balance_in_dollars - 3 * drink_price_in_dollars refill_in_dollars = 10 balance_in_dollars = balance_in_dollars + refill_in_dollars print(balance_in_dollars) explain in a few words what is this code doing write the code and run it to verify your results tracing 131 variables and assignment"><header class="ex-card-header"><div class="ex-card-title"><span class="ex-num">Variables and Assignment <span class="ex-num-n">#32</span></span><span class="ex-id">id #131</span></div><div class="ex-tags-row"><span class="ex-tag" data-tag="tracing">tracing</span></div></header><div class="ex-card-body"><p>Build a tracing table of the following code.
balance_in_dollars = 25
snack_price_in_dollars = 4
drink_price_in_dollars = 3
balance_in_dollars = balance_in_dollars - 2 * snack_price_in_dollars
balance_in_dollars = balance_in_dollars - 3 * drink_price_in_dollars
refill_in_dollars = 10
balance_in_dollars = balance_in_dollars + refill_in_dollars
print(balance_in_dollars)
Explain in a few words what is this code doing
Write the code and run it to verify your results</p><pre><code class="language-python">balance_in_dollars = 25
snack_price_in_dollars = 4
drink_price_in_dollars = 3
balance_in_dollars = balance_in_dollars - 2 * snack_price_in_dollars
balance_in_dollars = balance_in_dollars - 3 * drink_price_in_dollars
refill_in_dollars = 10
balance_in_dollars = balance_in_dollars + refill_in_dollars
print(balance_in_dollars)</code></pre></div></article>
<article class="ex-card" data-cat="variables" data-tags="tracing" data-id="132" data-search="build a tracing table of the following code. step_height_cm = 18 steps_climbed = 200 total_height_cm = step_height_cm * steps_climbed steps_down = 40 total_height_cm = total_height_cm - steps_down * step_height_cm floor_height_cm = 400 floors_climbed = total_height_cm // floor_height_cm remaining_height_cm = total_height_cm % floor_height_cm print(total_height_cm, floors_climbed, remaining_height_cm) explain in a few words what is this code doing write the code and run it to verify your results tracing 132 variables and assignment"><header class="ex-card-header"><div class="ex-card-title"><span class="ex-num">Variables and Assignment <span class="ex-num-n">#33</span></span><span class="ex-id">id #132</span></div><div class="ex-tags-row"><span class="ex-tag" data-tag="tracing">tracing</span></div></header><div class="ex-card-body"><p>Build a tracing table of the following code.
step_height_cm = 18
steps_climbed = 200
total_height_cm = step_height_cm * steps_climbed
steps_down = 40
total_height_cm = total_height_cm - steps_down * step_height_cm
floor_height_cm = 400
floors_climbed = total_height_cm // floor_height_cm
remaining_height_cm = total_height_cm % floor_height_cm</p>
<p>print(total_height_cm, floors_climbed, remaining_height_cm)
Explain in a few words what is this code doing
Write the code and run it to verify your results</p><pre><code class="language-python">step_height_cm = 18
steps_climbed = 200
total_height_cm = step_height_cm * steps_climbed
steps_down = 40
total_height_cm = total_height_cm - steps_down * step_height_cm
floor_height_cm = 400
floors_climbed = total_height_cm // floor_height_cm
remaining_height_cm = total_height_cm % floor_height_cm

print(total_height_cm, floors_climbed, remaining_height_cm)</code></pre></div></article>
<article class="ex-card" data-cat="variables" data-tags="tracing" data-id="133" data-search="build a tracing table of the following code. backpack_weight_kg = 4.3 math_textbook_weight_kg = 1.2 lunch_weight_kg = 0.8 backpack_weight_kg = backpack_weight_kg + math_textbook_weight_kg backpack_weight_kg = backpack_weight_kg - lunch_weight_kg print(backpack_weight_kg) explain in a few words what is this code doing write the code and run it to verify your results tracing 133 variables and assignment"><header class="ex-card-header"><div class="ex-card-title"><span class="ex-num">Variables and Assignment <span class="ex-num-n">#34</span></span><span class="ex-id">id #133</span></div><div class="ex-tags-row"><span class="ex-tag" data-tag="tracing">tracing</span></div></header><div class="ex-card-body"><p>Build a tracing table of the following code.
backpack_weight_kg = 4.3
math_textbook_weight_kg = 1.2
lunch_weight_kg = 0.8
backpack_weight_kg = backpack_weight_kg + math_textbook_weight_kg
backpack_weight_kg = backpack_weight_kg - lunch_weight_kg
print(backpack_weight_kg)
Explain in a few words what is this code doing
Write the code and run it to verify your results</p><pre><code class="language-python">backpack_weight_kg = 4.3
math_textbook_weight_kg = 1.2
lunch_weight_kg = 0.8
backpack_weight_kg = backpack_weight_kg + math_textbook_weight_kg
backpack_weight_kg = backpack_weight_kg - lunch_weight_kg
print(backpack_weight_kg)</code></pre></div></article>
<article class="ex-card" data-cat="variables" data-tags="tracing" data-id="134" data-search="build a tracing table of the following code. height_in_meters = 37 stairs_in_meters = 5 height_in_meters = height_in_meters + 5 * stairs_in_meters floors = height_in_meters // 10 left = height_in_meters % 10 print(height_in_meters, floors, left) explain in a few words what is this code doing write the code and run it to verify your results tracing 134 variables and assignment"><header class="ex-card-header"><div class="ex-card-title"><span class="ex-num">Variables and Assignment <span class="ex-num-n">#35</span></span><span class="ex-id">id #134</span></div><div class="ex-tags-row"><span class="ex-tag" data-tag="tracing">tracing</span></div></header><div class="ex-card-body"><p>Build a tracing table of the following code.
height_in_meters = 37
stairs_in_meters = 5
height_in_meters = height_in_meters + 5 * stairs_in_meters
floors = height_in_meters // 10
left = height_in_meters % 10
print(height_in_meters, floors, left)
Explain in a few words what is this code doing
Write the code and run it to verify your results</p><pre><code class="language-python">height_in_meters = 37
stairs_in_meters = 5
height_in_meters = height_in_meters + 5 * stairs_in_meters
floors = height_in_meters // 10
left = height_in_meters % 10
print(height_in_meters, floors, left)</code></pre></div></article>
<article class="ex-card" data-cat="variables" data-tags="tracing" data-id="135" data-search="build a tracing table of the following code. used_storage_gb = 52 deleted_storage_gb = 3 used_storage_gb = used_storage_gb - deleted_storage_gb downloaded_storage_gb = 7 used_storage_gb = used_storage_gb + downloaded_storage_gb full_10gb_blocks = used_storage_gb // 10 remaining_gb = used_storage_gb % 10 print(used_storage_gb, full_10gb_blocks, remaining_gb) explain in a few words what is this code doing write the code and run it to verify your results tracing 135 variables and assignment"><header class="ex-card-header"><div class="ex-card-title"><span class="ex-num">Variables and Assignment <span class="ex-num-n">#36</span></span><span class="ex-id">id #135</span></div><div class="ex-tags-row"><span class="ex-tag" data-tag="tracing">tracing</span></div></header><div class="ex-card-body"><p>Build a tracing table of the following code.
used_storage_gb = 52
deleted_storage_gb = 3
used_storage_gb = used_storage_gb - deleted_storage_gb
downloaded_storage_gb = 7
used_storage_gb = used_storage_gb + downloaded_storage_gb
full_10gb_blocks = used_storage_gb // 10
remaining_gb = used_storage_gb % 10
print(used_storage_gb, full_10gb_blocks, remaining_gb)
Explain in a few words what is this code doing
Write the code and run it to verify your results</p><pre><code class="language-python">used_storage_gb = 52
deleted_storage_gb = 3
used_storage_gb = used_storage_gb - deleted_storage_gb
downloaded_storage_gb = 7
used_storage_gb = used_storage_gb + downloaded_storage_gb
full_10gb_blocks = used_storage_gb // 10
remaining_gb = used_storage_gb % 10
print(used_storage_gb, full_10gb_blocks, remaining_gb)</code></pre></div></article>
<article class="ex-card" data-cat="variables" data-tags="tracing" data-id="136" data-search="build a tracing table for the following code. game_minutes = 56 new_session_minutes = 18 game_minutes = game_minutes + new_session_minutes hours_played = game_minutes / 60 print(game_minutes, hours_played) explain in a few words what is this code doing tracing 136 variables and assignment"><header class="ex-card-header"><div class="ex-card-title"><span class="ex-num">Variables and Assignment <span class="ex-num-n">#37</span></span><span class="ex-id">id #136</span></div><div class="ex-tags-row"><span class="ex-tag" data-tag="tracing">tracing</span></div></header><div class="ex-card-body"><p>Build a tracing table for the following code.
game_minutes = 56
new_session_minutes = 18
game_minutes = game_minutes + new_session_minutes
hours_played = game_minutes / 60
print(game_minutes, hours_played)
Explain in a few words what is this code doing</p><pre><code class="language-python">game_minutes = 56
new_session_minutes = 18
game_minutes = game_minutes + new_session_minutes
hours_played = game_minutes / 60
print(game_minutes, hours_played)</code></pre></div></article>
<article class="ex-card" data-cat="variables" data-tags="word code" data-id="137" data-search="a water bottle contains 750 milliliters. a student drinks 5 bottles during the week. create a code to compute how many liters of water they drank in total. word code 137 variables and assignment"><header class="ex-card-header"><div class="ex-card-title"><span class="ex-num">Variables and Assignment <span class="ex-num-n">#38</span></span><span class="ex-id">id #137</span></div><div class="ex-tags-row"><span class="ex-tag" data-tag="word">word</span><span class="ex-tag" data-tag="code">code</span></div></header><div class="ex-card-body"><p>A water bottle contains 750 milliliters. A student drinks 5 bottles during the week. Create a code to compute how many liters of water they drank in total.</p></div></article>
<article class="ex-card" data-cat="variables" data-tags="word code" data-id="138" data-search="a train travels 180 kilometers in 2 hours. create a code to compute the average speed in km/h. word code 138 variables and assignment"><header class="ex-card-header"><div class="ex-card-title"><span class="ex-num">Variables and Assignment <span class="ex-num-n">#39</span></span><span class="ex-id">id #138</span></div><div class="ex-tags-row"><span class="ex-tag" data-tag="word">word</span><span class="ex-tag" data-tag="code">code</span></div></header><div class="ex-card-body"><p>A train travels 180 kilometers in 2 hours. Create a code to compute the average speed in km/h.</p></div></article>
<article class="ex-card" data-cat="variables" data-tags="word code" data-id="139" data-search="a car consumes 6.5 liters of fuel per 100 kilometers. create a code to compute how many liters are needed for a 450 km trip. word code 139 variables and assignment"><header class="ex-card-header"><div class="ex-card-title"><span class="ex-num">Variables and Assignment <span class="ex-num-n">#40</span></span><span class="ex-id">id #139</span></div><div class="ex-tags-row"><span class="ex-tag" data-tag="word">word</span><span class="ex-tag" data-tag="code">code</span></div></header><div class="ex-card-body"><p>A car consumes 6.5 liters of fuel per 100 kilometers. Create a code to compute how many liters are needed for a 450 km trip.</p></div></article>
<article class="ex-card" data-cat="variables" data-tags="word code" data-id="140" data-search="a phone costs 599 euros. a store offers a 15% discount. create a code to compute the final price after discount. word code 140 variables and assignment"><header class="ex-card-header"><div class="ex-card-title"><span class="ex-num">Variables and Assignment <span class="ex-num-n">#41</span></span><span class="ex-id">id #140</span></div><div class="ex-tags-row"><span class="ex-tag" data-tag="word">word</span><span class="ex-tag" data-tag="code">code</span></div></header><div class="ex-card-body"><p>A phone costs 599 euros. A store offers a 15% discount. Create a code to compute the final price after discount.</p></div></article>
<article class="ex-card" data-cat="functions" data-tags="type calculation" data-id="200" data-search="we define the function compute in python. def compute(x): return 3*x+1 what is the parameter of this function? what does the command compute(-4) return? determine the value of n such that compute(n) returns the value 10. reproduce the code above and check your answers by running the appropriate commands. type calculation 200 functions"><header class="ex-card-header"><div class="ex-card-title"><span class="ex-num">Functions <span class="ex-num-n">#1</span></span><span class="ex-id">id #200</span></div><div class="ex-tags-row"><span class="ex-tag" data-tag="type">type</span><span class="ex-tag" data-tag="calculation">calculation</span></div></header><div class="ex-card-body"><p>We define the function compute in Python.</p>
<p>def compute(x):
    return 3*x+1
What is the parameter of this function?
What does the command compute(-4) return?
Determine the value of n such that compute(n) returns the value 10.
Reproduce the code above and check your answers by running the appropriate commands.</p><pre><code class="language-python">def compute(x):
    return 3*x+1</code></pre></div></article>
<article class="ex-card" data-cat="functions" data-tags="type calculation" data-id="201" data-search="we wrote the function exercise1 below : def exercise1(a): return 2*a + 1 how many parameters does this function have, and which ones? what does the function exercice1 return when you type the following instructions? print(exercice1(2)) print(exercice1(5)) print(exercice1(2.1)) type calculation 201 functions"><header class="ex-card-header"><div class="ex-card-title"><span class="ex-num">Functions <span class="ex-num-n">#2</span></span><span class="ex-id">id #201</span></div><div class="ex-tags-row"><span class="ex-tag" data-tag="type">type</span><span class="ex-tag" data-tag="calculation">calculation</span></div></header><div class="ex-card-body"><p>We wrote the function exercise1 below :</p>
<p>def exercise1(a):
    return 2*a + 1
How many parameters does this function have, and which ones?
What does the function exercice1 return when you type the following instructions?
print(exercice1(2))
print(exercice1(5))
print(exercice1(2.1))</p><pre><code class="language-python">def exercise1(a):
    return 2*a + 1</code></pre></div></article>
<article class="ex-card" data-cat="functions" data-tags="type calculation" data-id="202" data-search="we consider the function speed defined below: def speed(distance, time): return distance / time how many parameters does this function have, and which ones? we assume distance is given in kilometers and time in hours. we write print(speed(120,1.5)) and got the result 80. what does 80 represents? write in a code cell a function time that takes as parameters the distance d traveled at speed s and returns the corresponding time. type calculation 202 functions"><header class="ex-card-header"><div class="ex-card-title"><span class="ex-num">Functions <span class="ex-num-n">#3</span></span><span class="ex-id">id #202</span></div><div class="ex-tags-row"><span class="ex-tag" data-tag="type">type</span><span class="ex-tag" data-tag="calculation">calculation</span></div></header><div class="ex-card-body"><p>We consider the function speed defined below:</p>
<p>def speed(distance, time):
    return distance / time
How many parameters does this function have, and which ones?
We assume distance is given in kilometers and time in hours. We write print(speed(120,1.5)) and got the result 80. What does 80 represents?
Write in a code cell a function time that takes as parameters the distance d traveled at speed s and returns the corresponding time.</p><pre><code class="language-python">def speed(distance, time):
    return distance / time</code></pre></div></article>
<article class="ex-card" data-cat="functions" data-tags="type calculation" data-id="203" data-search="determine the type of each number below. reproduce the table in a new text cell of your notebook and fill it with the corresponding type values. use the type() function in python to write a code cell that verifies whether your answers are correct. type calculation 203 functions"><header class="ex-card-header"><div class="ex-card-title"><span class="ex-num">Functions <span class="ex-num-n">#4</span></span><span class="ex-id">id #203</span></div><div class="ex-tags-row"><span class="ex-tag" data-tag="type">type</span><span class="ex-tag" data-tag="calculation">calculation</span></div></header><div class="ex-card-body"><p>Determine the type of each number below.
Reproduce the table in a new text cell of your notebook and fill it with the corresponding type values.
Use the type() function in Python to write a code cell that verifies whether your answers are correct.</p><table>  <thead><tr><th>Number</th><th>Type</th></tr></thead><tbody><tr><td>5</td><td>·</td></tr><tr><td>5.8</td><td>·</td></tr><tr><td>5.0</td><td>·</td></tr></tbody></table></div></article>
<article class="ex-card" data-cat="functions" data-tags="type calculation" data-id="204" data-search="in a new code cell of your notebook, compute: 25 + 37 102 − 48 15 × 7 144 ÷ 12 72 93 type calculation 204 functions"><header class="ex-card-header"><div class="ex-card-title"><span class="ex-num">Functions <span class="ex-num-n">#5</span></span><span class="ex-id">id #204</span></div><div class="ex-tags-row"><span class="ex-tag" data-tag="type">type</span><span class="ex-tag" data-tag="calculation">calculation</span></div></header><div class="ex-card-body"><p>In a new code cell of your notebook, compute:</p>
<p>25 + 37
102 − 48
15 × 7
144 ÷ 12
72
93</p></div></article>
<article class="ex-card" data-cat="functions" data-tags="type calculation" data-id="205" data-search="in a new code cell of your notebook, compute in python the value of: 34 + 58 205 − 397 -18 × 9 180 ÷ 15 82 54 type calculation 205 functions"><header class="ex-card-header"><div class="ex-card-title"><span class="ex-num">Functions <span class="ex-num-n">#6</span></span><span class="ex-id">id #205</span></div><div class="ex-tags-row"><span class="ex-tag" data-tag="type">type</span><span class="ex-tag" data-tag="calculation">calculation</span></div></header><div class="ex-card-body"><p>In a new code cell of your notebook, compute in Python the value of:</p>
<p>34 + 58
205 − 397
-18 × 9
180 ÷ 15
82
54</p></div></article>
<article class="ex-card" data-cat="functions" data-tags="type calculation" data-id="206" data-search="in a new code cell of your notebook, compute the following formula: note: a formula image was provided in the original exercise type calculation 206 functions"><header class="ex-card-header"><div class="ex-card-title"><span class="ex-num">Functions <span class="ex-num-n">#7</span></span><span class="ex-id">id #206</span></div><div class="ex-tags-row"><span class="ex-tag" data-tag="type">type</span><span class="ex-tag" data-tag="calculation">calculation</span></div></header><div class="ex-card-body"><p>In a new code cell of your notebook, compute the following formula:</p>
<p>Note: A formula image was provided in the original exercise</p></div></article>
<article class="ex-card" data-cat="functions" data-tags="type calculation" data-id="207" data-search="in a new code cell of your notebook, answer the following questions: compute the quotient of the integer division of 458 by 12. compute the remainder when 458 is divided by 12. verify that: 458 = 12 × quotient + remainder. type calculation 207 functions"><header class="ex-card-header"><div class="ex-card-title"><span class="ex-num">Functions <span class="ex-num-n">#8</span></span><span class="ex-id">id #207</span></div><div class="ex-tags-row"><span class="ex-tag" data-tag="type">type</span><span class="ex-tag" data-tag="calculation">calculation</span></div></header><div class="ex-card-body"><p>In a new code cell of your notebook, answer the following questions:</p>
<p>Compute the quotient of the integer division of 458 by 12.
Compute the remainder when 458 is divided by 12.
Verify that: 458 = 12 × quotient + remainder.</p></div></article>
<article class="ex-card" data-cat="functions" data-tags="type calculation" data-id="208" data-search="in a new code cell of your notebook, answer the following questions: compute the quotient of the integer division of 765 by 53. compute the remainder when 765 is divided by 53. verify that: 765 = 53 × quotient + remainder. type calculation 208 functions"><header class="ex-card-header"><div class="ex-card-title"><span class="ex-num">Functions <span class="ex-num-n">#9</span></span><span class="ex-id">id #208</span></div><div class="ex-tags-row"><span class="ex-tag" data-tag="type">type</span><span class="ex-tag" data-tag="calculation">calculation</span></div></header><div class="ex-card-body"><p>In a new code cell of your notebook, answer the following questions:</p>
<p>Compute the quotient of the integer division of 765 by 53.
Compute the remainder when 765 is divided by 53.
Verify that: 765 = 53 × quotient + remainder.</p></div></article>
<article class="ex-card" data-cat="functions" data-tags="type calculation" data-id="209" data-search="in a new code cell of your notebook, answer the following questions: compute the quotient of the integer division of 512 by 17. compute the remainder when 512 is divided by 17. verify that: 512 = 17 × quotient + remainder. type calculation 209 functions"><header class="ex-card-header"><div class="ex-card-title"><span class="ex-num">Functions <span class="ex-num-n">#10</span></span><span class="ex-id">id #209</span></div><div class="ex-tags-row"><span class="ex-tag" data-tag="type">type</span><span class="ex-tag" data-tag="calculation">calculation</span></div></header><div class="ex-card-body"><p>In a new code cell of your notebook, answer the following questions:</p>
<p>Compute the quotient of the integer division of 512 by 17.
Compute the remainder when 512 is divided by 17.
Verify that: 512 = 17 × quotient + remainder.</p></div></article>
<article class="ex-card" data-cat="functions" data-tags="type calculation" data-id="210" data-search="a gallery grid shows 28 photos per page. you have 1,145 photos. in a new code cell of your notebook, answer the questions below: how many full pages? how many photos on the last page? type calculation 210 functions"><header class="ex-card-header"><div class="ex-card-title"><span class="ex-num">Functions <span class="ex-num-n">#11</span></span><span class="ex-id">id #210</span></div><div class="ex-tags-row"><span class="ex-tag" data-tag="type">type</span><span class="ex-tag" data-tag="calculation">calculation</span></div></header><div class="ex-card-body"><p>A gallery grid shows 28 photos per page. You have 1,145 photos. In a new code cell of your notebook, answer the questions below:</p>
<p>How many full pages?
How many photos on the last page?</p></div></article>
<article class="ex-card" data-cat="functions" data-tags="type calculation" data-id="211" data-search="in a new code cell of your notebook, answer the following questions: 8345 seconds has passed since midnight. what time of day does that correspond to, in format hh:mm:ss? verify your answer by taking the time you found and converting it back into seconds since midnight to check that your result is correct. type calculation 211 functions"><header class="ex-card-header"><div class="ex-card-title"><span class="ex-num">Functions <span class="ex-num-n">#12</span></span><span class="ex-id">id #211</span></div><div class="ex-tags-row"><span class="ex-tag" data-tag="type">type</span><span class="ex-tag" data-tag="calculation">calculation</span></div></header><div class="ex-card-body"><p>In a new code cell of your notebook, answer the following questions:</p>
<p>8345 seconds has passed since midnight. What time of day does that correspond to, in format HH:mm:ss?
Verify your answer by taking the time you found and converting it back into seconds since midnight to check that your result is correct.</p></div></article>
<article class="ex-card" data-cat="functions" data-tags="type calculation" data-id="212" data-search="in a new code cell of your notebook, answer the following questions: 7384 seconds has passed since midnight. what time of day does that correspond to, in format hh:mm:ss? verify your answer by taking the time you found and converting it back into seconds since midnight to check that your result is correct. type calculation 212 functions"><header class="ex-card-header"><div class="ex-card-title"><span class="ex-num">Functions <span class="ex-num-n">#13</span></span><span class="ex-id">id #212</span></div><div class="ex-tags-row"><span class="ex-tag" data-tag="type">type</span><span class="ex-tag" data-tag="calculation">calculation</span></div></header><div class="ex-card-body"><p>In a new code cell of your notebook, answer the following questions:</p>
<p>7384 seconds has passed since midnight. What time of day does that correspond to, in format HH:mm:ss?
Verify your answer by taking the time you found and converting it back into seconds since midnight to check that your result is correct.</p></div></article>
<article class="ex-card" data-cat="functions" data-tags="type calculation" data-id="213" data-search="the year has 365 days. in a new code cell of your notebook, answer the following questions: how many full weeks are there? how many days are left over? type calculation 213 functions"><header class="ex-card-header"><div class="ex-card-title"><span class="ex-num">Functions <span class="ex-num-n">#14</span></span><span class="ex-id">id #213</span></div><div class="ex-tags-row"><span class="ex-tag" data-tag="type">type</span><span class="ex-tag" data-tag="calculation">calculation</span></div></header><div class="ex-card-body"><p>The year has 365 days. In a new code cell of your notebook, answer the following questions:</p>
<p>How many full weeks are there?
How many days are left over?</p></div></article>
<article class="ex-card" data-cat="functions" data-tags="tracing code" data-id="214" data-search="in a new code cell of your notebook, answer the following questions: is 211 a divisor of 7,654,236? is 1,001 a divisor of 123,456,333? is 997 a divisor of 987,654,321? is 37 a divisor of 111,111,111? tracing code 214 functions"><header class="ex-card-header"><div class="ex-card-title"><span class="ex-num">Functions <span class="ex-num-n">#15</span></span><span class="ex-id">id #214</span></div><div class="ex-tags-row"><span class="ex-tag" data-tag="tracing">tracing</span><span class="ex-tag" data-tag="code">code</span></div></header><div class="ex-card-body"><p>In a new code cell of your notebook, answer the following questions:</p>
<p>Is 211 a divisor of 7,654,236?
Is 1,001 a divisor of 123,456,333?
Is 997 a divisor of 987,654,321?
Is 37 a divisor of 111,111,111?</p></div></article>
<article class="ex-card" data-cat="functions" data-tags="tracing code" data-id="215" data-search="trace the following code def mix(a, b): c = a * 2 d = c - b return d + 1 x = 3 y = 5 z = mix(x + 1, y) print(z) write the code and run it to verify your results tracing code 215 functions"><header class="ex-card-header"><div class="ex-card-title"><span class="ex-num">Functions <span class="ex-num-n">#16</span></span><span class="ex-id">id #215</span></div><div class="ex-tags-row"><span class="ex-tag" data-tag="tracing">tracing</span><span class="ex-tag" data-tag="code">code</span></div></header><div class="ex-card-body"><p>Trace the following code
def mix(a, b):
    c = a * 2
    d = c - b
    return d + 1</p>
<p>x = 3
y = 5
z = mix(x + 1, y)
print(z)
Write the code and run it to verify your results</p><pre><code class="language-python">def mix(a, b):
    c = a * 2
    d = c - b
    return d + 1

x = 3
y = 5
z = mix(x + 1, y)
print(z)</code></pre></div></article>
<article class="ex-card" data-cat="functions" data-tags="tracing code" data-id="216" data-search="we run the following python script: var = 3 var = var + 5 var = 2 * var + 1 var = 1 - var reproduce in markdown and complete the table below, showing the value contained in the variable var after executing each line of the script. indicate the type of this variable – integer, floating-point number, or string. tracing code 216 functions"><header class="ex-card-header"><div class="ex-card-title"><span class="ex-num">Functions <span class="ex-num-n">#17</span></span><span class="ex-id">id #216</span></div><div class="ex-tags-row"><span class="ex-tag" data-tag="tracing">tracing</span><span class="ex-tag" data-tag="code">code</span></div></header><div class="ex-card-body"><p>We run the following Python script:</p>
<p>var = 3
var = var + 5
var = 2 * var + 1
var = 1 - var
Reproduce in markdown and complete the table below, showing the value contained in the variable var after executing each line of the script.
Indicate the type of this variable – integer, floating-point number, or string.</p><table>  <thead><tr><th>Step</th><th>Line</th><th>What happens</th><th>var</th></tr></thead><tbody><tr><td>1</td><td>·</td><td>·</td><td>·</td></tr><tr><td>2</td><td>·</td><td>·</td><td>·</td></tr><tr><td>3</td><td>·</td><td>·</td><td>·</td></tr><tr><td>4</td><td>·</td><td>·</td><td>·</td></tr></tbody></table><pre><code class="language-python">var = 3
var = var + 5
var = 2 * var + 1
var = 1 - var</code></pre></div></article>
<article class="ex-card" data-cat="conditionals" data-tags="type calculation" data-id="300" data-search="we run the following python script: a = 2 a = a * a a = a * a a = a * a reproduce in markdown and complete the table below, showing the value contained in the variable a after executing each line of the script. indicate the type of this variable – integer, floating-point number, or string. how could we have obtained the same result directly in line 2 (in a single instruction) without repeating the operations? type calculation 300 booleans and conditionals"><header class="ex-card-header"><div class="ex-card-title"><span class="ex-num">Booleans and Conditionals <span class="ex-num-n">#1</span></span><span class="ex-id">id #300</span></div><div class="ex-tags-row"><span class="ex-tag" data-tag="type">type</span><span class="ex-tag" data-tag="calculation">calculation</span></div></header><div class="ex-card-body"><p>We run the following Python script:</p>
<p>a = 2
a = a * a
a = a * a
a = a * a
Reproduce in markdown and complete the table below, showing the value contained in the variable a after executing each line of the script.
Indicate the type of this variable – integer, floating-point number, or string. How could we have obtained the same result directly in line 2 (in a single instruction) without repeating the operations?</p><table>  <thead><tr><th>Step</th><th>Line</th><th>What happens</th><th>a</th></tr></thead><tbody><tr><td>1</td><td>·</td><td>·</td><td>·</td></tr><tr><td>2</td><td>·</td><td>·</td><td>·</td></tr><tr><td>3</td><td>·</td><td>·</td><td>·</td></tr><tr><td>4</td><td>·</td><td>·</td><td>·</td></tr></tbody></table><pre><code class="language-python">a = 2
a = a * a
a = a * a
a = a * a</code></pre></div></article>
<article class="ex-card" data-cat="conditionals" data-tags="type calculation" data-id="301" data-search="in the box below, several variables have been defined. a = 5.2 b = &quot;hello&quot; c = 6 d = 13 // 6 e = &quot;choose an integer number&quot; f = a + c g = c - 10 h = (26 + 4*2 - (12 + 6*3)) / 2 reproduce the following table in markdown and give for each variable its value, and its type. reproduce the code above. use print() and type() to check your answers. type calculation 301 booleans and conditionals"><header class="ex-card-header"><div class="ex-card-title"><span class="ex-num">Booleans and Conditionals <span class="ex-num-n">#2</span></span><span class="ex-id">id #301</span></div><div class="ex-tags-row"><span class="ex-tag" data-tag="type">type</span><span class="ex-tag" data-tag="calculation">calculation</span></div></header><div class="ex-card-body"><p>In the box below, several variables have been defined.</p>
<p>A = 5.2
B = "Hello"
C = 6
D = 13 // 6 
E = "Choose an integer number"
F = A + C
G = C - 10
H = (26 + 4<em>2 - (12 + 6</em>3)) / 2
Reproduce the following table in markdown and give for each variable its value, and its type.
Reproduce the code above. Use print() and type() to check your answers.</p><table>  <thead><tr><th>Name</th><th>Value</th><th>Type</th></tr></thead><tbody><tr><td>A</td><td>·</td><td>·</td></tr><tr><td>B</td><td>·</td><td>·</td></tr><tr><td>C</td><td>·</td><td>·</td></tr><tr><td>D</td><td>·</td><td>·</td></tr><tr><td>E</td><td>·</td><td>·</td></tr><tr><td>F</td><td>·</td><td>·</td></tr><tr><td>G</td><td>·</td><td>·</td></tr><tr><td>H</td><td>·</td><td>·</td></tr></tbody></table><pre><code class="language-python">A = 5.2
B = &quot;Hello&quot;
C = 6
D = 13 // 6 
E = &quot;Choose an integer number&quot;
F = A + C
G = C - 10
H = (26 + 4*2 - (12 + 6*3)) / 2</code></pre></div></article>
<article class="ex-card" data-cat="conditionals" data-tags="type calculation" data-id="302" data-search="in the box below, several variables have been defined. a = float(&quot;6&quot;) / 4 b = 25 // (2 + 3) c = 7 % 3 * 2 d = (2.0 + 3) * 2 - 5 / 2 e = &quot;0&quot; * 3 + str(2 ** 3) f = int(&quot;12&quot; + &quot;3&quot;) g = -3 ** 2 h = g - 5.0 reproduce the following table in markdown and give for each variable its value, and its type. reproduce the code above. use print() and type() to check your answers. type calculation 302 booleans and conditionals"><header class="ex-card-header"><div class="ex-card-title"><span class="ex-num">Booleans and Conditionals <span class="ex-num-n">#3</span></span><span class="ex-id">id #302</span></div><div class="ex-tags-row"><span class="ex-tag" data-tag="type">type</span><span class="ex-tag" data-tag="calculation">calculation</span></div></header><div class="ex-card-body"><p>In the box below, several variables have been defined.</p>
<p>A = float("6") / 4
B = 25 // (2 + 3)
C = 7 % 3 * 2
D = (2.0 + 3) * 2 - 5 / 2
E = "0" * 3 + str(2 ** 3)
F = int("12" + "3")
G = -3 ** 2
H = G - 5.0
Reproduce the following table in markdown and give for each variable its value, and its type.
Reproduce the code above. Use print() and type() to check your answers.</p><table>  <thead><tr><th>Name</th><th>Value</th><th>Type</th></tr></thead><tbody><tr><td>A</td><td>·</td><td>·</td></tr><tr><td>B</td><td>·</td><td>·</td></tr><tr><td>C</td><td>·</td><td>·</td></tr><tr><td>D</td><td>·</td><td>·</td></tr><tr><td>E</td><td>·</td><td>·</td></tr><tr><td>F</td><td>·</td><td>·</td></tr><tr><td>G</td><td>·</td><td>·</td></tr><tr><td>H</td><td>·</td><td>·</td></tr></tbody></table><pre><code class="language-python">A = float(&quot;6&quot;) / 4
B = 25 // (2 + 3)
C = 7 % 3 * 2
D = (2.0 + 3) * 2 - 5 / 2
E = &quot;0&quot; * 3 + str(2 ** 3)
F = int(&quot;12&quot; + &quot;3&quot;)
G = -3 ** 2
H = G - 5.0</code></pre></div></article>
<article class="ex-card" data-cat="conditionals" data-tags="type calculation" data-id="303" data-search="we consider the following python script: number = 0.2 number = number + 0.1 conjecture what value the variable number will have after executing the script. write and run the script, and use print(number) to display the final result. describe what you observe. in python, calculations with floating-point numbers are not always exact, because python uses approximations to perform these calculations. type calculation 303 booleans and conditionals"><header class="ex-card-header"><div class="ex-card-title"><span class="ex-num">Booleans and Conditionals <span class="ex-num-n">#4</span></span><span class="ex-id">id #303</span></div><div class="ex-tags-row"><span class="ex-tag" data-tag="type">type</span><span class="ex-tag" data-tag="calculation">calculation</span></div></header><div class="ex-card-body"><p>We consider the following Python script:</p>
<p>number = 0.2
number = number + 0.1
Conjecture what value the variable number will have after executing the script.
Write and run the script, and use print(number) to display the final result.
Describe what you observe.</p>
<p>In Python, calculations with floating-point numbers are not always exact, because Python uses approximations to perform these calculations.</p><pre><code class="language-python">number = 0.2
number = number + 0.1</code></pre></div></article>
<article class="ex-card" data-cat="conditionals" data-tags="type calculation" data-id="304" data-search="we want to write a code that swaps the content of two variables, no matter what values they contain. a = 5 b = 2 # your code here print(a) # should be 2 print(b) # should be 5 copy the code above and replace the comment with the instructions needed to exchange the content of a and b. change the first two lines so that: a = 4 and b = 3 run your code again and verify that after execution: a displays 3 and b displays 4 iterate until your code works, whatever the value of a and b type calculation 304 booleans and conditionals"><header class="ex-card-header"><div class="ex-card-title"><span class="ex-num">Booleans and Conditionals <span class="ex-num-n">#5</span></span><span class="ex-id">id #304</span></div><div class="ex-tags-row"><span class="ex-tag" data-tag="type">type</span><span class="ex-tag" data-tag="calculation">calculation</span></div></header><div class="ex-card-body"><p>We want to write a code that swaps the content of two variables, no matter what values they contain.</p>
<p>a = 5
b = 2</p>
<h1>Your code here</h1>
<p>print(a) # should be 2
print(b) # should be 5
Copy the code above and replace the comment with the instructions needed to exchange the content of a and b.
Change the first two lines so that: a = 4 and b = 3
Run your code again and verify that after execution: a displays 3 and b displays 4
Iterate until your code works, whatever the value of a and b</p><pre><code class="language-python">a = 5
b = 2
# Your code here
print(a) # should be 2
print(b) # should be 5</code></pre></div></article>
<article class="ex-card" data-cat="conditionals" data-tags="type calculation" data-id="305" data-search="we consider a rectangular parallelepiped abcdefgh such that ab=l, bc=l, and ae=h. define the 3 variables l, l and h and give them initial values write a code that calculates and displays the volume of this rectangular box as well as its lateral surface area, given the values of l, l and h test your code with a few values l, l, h for which it&#x27;s easy to predict the result. type calculation 305 booleans and conditionals"><header class="ex-card-header"><div class="ex-card-title"><span class="ex-num">Booleans and Conditionals <span class="ex-num-n">#6</span></span><span class="ex-id">id #305</span></div><div class="ex-tags-row"><span class="ex-tag" data-tag="type">type</span><span class="ex-tag" data-tag="calculation">calculation</span></div></header><div class="ex-card-body"><p>We consider a rectangular parallelepiped ABCDEFGH such that AB=L, BC=l, and AE=h.</p>
<p>Define the 3 variables L, l and h and give them initial values
Write a code that calculates and displays the volume of this rectangular box as well as its lateral surface area, given the values of L, l and h
Test your code with a few values L, l, h for which it's easy to predict the result.</p></div></article>
<article class="ex-card" data-cat="conditionals" data-tags="type calculation" data-id="306" data-search="in each case, write the result of those 2 codes length = 5 width = 10 length * width from math import pi radius = 3 pi * radius ** 2 type calculation 306 booleans and conditionals"><header class="ex-card-header"><div class="ex-card-title"><span class="ex-num">Booleans and Conditionals <span class="ex-num-n">#7</span></span><span class="ex-id">id #306</span></div><div class="ex-tags-row"><span class="ex-tag" data-tag="type">type</span><span class="ex-tag" data-tag="calculation">calculation</span></div></header><div class="ex-card-body"><p>In each case, write the result of those 2 codes</p>
<p>length = 5
width = 10
length * width
from math import pi
radius = 3
pi * radius ** 2</p><pre><code class="language-python">length = 5
width = 10
length * width</code></pre><pre><code class="language-python">from math import pi
radius = 3
pi * radius ** 2</code></pre></div></article>
<article class="ex-card" data-cat="conditionals" data-tags="type calculation" data-id="307" data-search="what is the value of the variable energy? mass = 50 speed = 12 energy = 0.5 * mass * speed ** 2 type calculation 307 booleans and conditionals"><header class="ex-card-header"><div class="ex-card-title"><span class="ex-num">Booleans and Conditionals <span class="ex-num-n">#8</span></span><span class="ex-id">id #307</span></div><div class="ex-tags-row"><span class="ex-tag" data-tag="type">type</span><span class="ex-tag" data-tag="calculation">calculation</span></div></header><div class="ex-card-body"><p>What is the value of the variable energy?</p>
<p>mass = 50
speed = 12
energy = 0.5 * mass * speed ** 2</p><pre><code class="language-python">mass = 50
speed = 12
energy = 0.5 * mass * speed ** 2</code></pre></div></article>
<article class="ex-card" data-cat="conditionals" data-tags="type calculation" data-id="308" data-search="the monthly rent for an apartment is $500 in 2018. it increases by 5% in 2019. write the following instructions: rent_in_dollars = 500 increase_rate = 0.05 the tenant wants to calculate the amount of the increase and the new rent price in 2019. combine the input variables in a code cell to compute those information and assign them respectively to two variables called raise_in_dollars and new_price_in_dollars, then complete the instructions in python and display the result. type calculation 308 booleans and conditionals"><header class="ex-card-header"><div class="ex-card-title"><span class="ex-num">Booleans and Conditionals <span class="ex-num-n">#9</span></span><span class="ex-id">id #308</span></div><div class="ex-tags-row"><span class="ex-tag" data-tag="type">type</span><span class="ex-tag" data-tag="calculation">calculation</span></div></header><div class="ex-card-body"><p>The monthly rent for an apartment is $500 in 2018. It increases by 5% in 2019.</p>
<p>Write the following instructions:</p>
<p>rent_in_dollars = 500
increase_rate = 0.05
The tenant wants to calculate the amount of the increase and the new rent price in 2019. Combine the input variables in a code cell to compute those information and assign them respectively to two variables called raise_in_dollars and new_price_in_dollars, then complete the instructions in Python and display the result.</p><pre><code class="language-python">rent_in_dollars = 500
increase_rate = 0.05</code></pre></div></article>
<article class="ex-card" data-cat="bounded-loops" data-tags="type calculation" data-id="400" data-search="what result is displayed when you type the following instructions in a code cell? from math import sqrt a = sqrt(35) + 1 b = (sqrt(35) + 1) / 34 type calculation 400 bounded loops"><header class="ex-card-header"><div class="ex-card-title"><span class="ex-num">Bounded Loops <span class="ex-num-n">#1</span></span><span class="ex-id">id #400</span></div><div class="ex-tags-row"><span class="ex-tag" data-tag="type">type</span><span class="ex-tag" data-tag="calculation">calculation</span></div></header><div class="ex-card-body"><p>What result is displayed when you type the following instructions in a code cell?</p>
<p>from math import sqrt
a = sqrt(35) + 1
b = (sqrt(35) + 1) / 34</p><pre><code class="language-python">from math import sqrt
a = sqrt(35) + 1
b = (sqrt(35) + 1) / 34</code></pre></div></article>
<article class="ex-card" data-cat="bounded-loops" data-tags="type calculation" data-id="401" data-search="we define the following python function loop2: def loop2(t): for num in range(4): t = 2 - 3 * t return t what are the successive values taken by the variable num during the execution of this function? the command loop2(1) is entered. build the tracing table of the code. what value is returned as output? reproduce the code above and check your answers by adding the appropriate print commands. type calculation 401 bounded loops"><header class="ex-card-header"><div class="ex-card-title"><span class="ex-num">Bounded Loops <span class="ex-num-n">#2</span></span><span class="ex-id">id #401</span></div><div class="ex-tags-row"><span class="ex-tag" data-tag="type">type</span><span class="ex-tag" data-tag="calculation">calculation</span></div></header><div class="ex-card-body"><p>We define the following Python function loop2:</p>
<p>def loop2(t):
    for num in range(4):
        t = 2 - 3 * t
    return t
What are the successive values taken by the variable num during the execution of this function?
The command loop2(1) is entered. Build the tracing table of the code.
What value is returned as output?
Reproduce the code above and check your answers by adding the appropriate print commands.</p><pre><code class="language-python">def loop2(t):
    for num in range(4):
        t = 2 - 3 * t
    return t</code></pre></div></article>
<article class="ex-card" data-cat="bounded-loops" data-tags="type calculation" data-id="402" data-search="copy and complete the following python function so that it allows, for a parameter a entered as input, to multiply it by 4 a total of 10 times, then return the result of the calculation. def loop3(a): for num in range(...): a = ... return ... test your function with a few values for which it’s easy to predict the result. type calculation 402 bounded loops"><header class="ex-card-header"><div class="ex-card-title"><span class="ex-num">Bounded Loops <span class="ex-num-n">#3</span></span><span class="ex-id">id #402</span></div><div class="ex-tags-row"><span class="ex-tag" data-tag="type">type</span><span class="ex-tag" data-tag="calculation">calculation</span></div></header><div class="ex-card-body"><p>Copy and complete the following Python function so that it allows, for a parameter a entered as input, to multiply it by 4 a total of 10 times, then return the result of the calculation.
def loop3(a):
    for num in range(...):
        a = ...
    return ...
Test your function with a few values for which it’s easy to predict the result.</p><pre><code class="language-python">def loop3(a):
    for num in range(...):
        a = ...
    return ...</code></pre></div></article>
<article class="ex-card" data-cat="bounded-loops" data-tags="type calculation" data-id="403" data-search="explain what each of the 3 functions below will display def fun1() : for i in range(8) : print(i) def fun2(): for i in range(3,7) : print(i) def fun3(): for i in range(3,11,2) : print(i) test your function with a few simple values type calculation 403 bounded loops"><header class="ex-card-header"><div class="ex-card-title"><span class="ex-num">Bounded Loops <span class="ex-num-n">#4</span></span><span class="ex-id">id #403</span></div><div class="ex-tags-row"><span class="ex-tag" data-tag="type">type</span><span class="ex-tag" data-tag="calculation">calculation</span></div></header><div class="ex-card-body"><p>Explain what each of the 3 functions below will display
def fun1() :
    for i in range(8) :
        print(i)
def fun2():
    for i in range(3,7) :
        print(i)
def fun3():
    for i in range(3,11,2) :
        print(i)
Test your function with a few simple values</p><pre><code class="language-python">def fun1() :
    for i in range(8) :
        print(i)</code></pre><pre><code class="language-python">def fun2():
    for i in range(3,7) :
        print(i)</code></pre><pre><code class="language-python">def fun3():
    for i in range(3,11,2) :
        print(i)</code></pre></div></article>
<article class="ex-card" data-cat="bounded-loops" data-tags="type calculation" data-id="404" data-search="explain which sets of parameters of the range function produce the following values : 0, 1, 2, 3, 4 5, 6, 7, 8, 9 2, 5, 8, 11 all the odd integers from 1 to 2025 inclusive. test your function with a few simple values type calculation 404 bounded loops"><header class="ex-card-header"><div class="ex-card-title"><span class="ex-num">Bounded Loops <span class="ex-num-n">#5</span></span><span class="ex-id">id #404</span></div><div class="ex-tags-row"><span class="ex-tag" data-tag="type">type</span><span class="ex-tag" data-tag="calculation">calculation</span></div></header><div class="ex-card-body"><p>Explain which sets of parameters of the range function produce the following values :
0, 1, 2, 3, 4
5, 6, 7, 8, 9
2, 5, 8, 11
All the odd integers from 1 to 2025 inclusive.
Test your function with a few simple values</p></div></article>
<article class="ex-card" data-cat="bounded-loops" data-tags="type calculation" data-id="405" data-search="charlie executed the following python code before deleting certain elements from it. he got the result 2.375 def charlie(): for num in range(): x = x / 2 + 1 return print(charlie(5)) copy the code, find the three missing elements and add them back so that the script works as it did before. type calculation 405 bounded loops"><header class="ex-card-header"><div class="ex-card-title"><span class="ex-num">Bounded Loops <span class="ex-num-n">#6</span></span><span class="ex-id">id #405</span></div><div class="ex-tags-row"><span class="ex-tag" data-tag="type">type</span><span class="ex-tag" data-tag="calculation">calculation</span></div></header><div class="ex-card-body"><p>Charlie executed the following Python code before deleting certain elements from it. He got the result 2.375</p>
<p>def charlie():
    for num in range():
        x = x / 2 + 1
    return
print(charlie(5))</p>
<p>Copy the code, find the three missing elements and add them back so that the script works as it did before.</p><pre><code class="language-python">def charlie():
    for num in range():
        x = x / 2 + 1
    return
print(charlie(5))</code></pre></div></article>
<article class="ex-card" data-cat="bounded-loops" data-tags="type calculation" data-id="406" data-search="write in python a function div using a bounded loop, which takes as a parameter a (an integer or a float) and divides this number by 3 a total of 20 successive times. test your function with a few simple values. type calculation 406 bounded loops"><header class="ex-card-header"><div class="ex-card-title"><span class="ex-num">Bounded Loops <span class="ex-num-n">#7</span></span><span class="ex-id">id #406</span></div><div class="ex-tags-row"><span class="ex-tag" data-tag="type">type</span><span class="ex-tag" data-tag="calculation">calculation</span></div></header><div class="ex-card-body"><p>Write in Python a function div using a bounded loop, which takes as a parameter a (an integer or a float) and divides this number by 3 a total of 20 successive times.
Test your function with a few simple values.</p></div></article>
<article class="ex-card" data-cat="bounded-loops" data-tags="type calculation" data-id="407" data-search="write in python a function power, using a bounded loop, which takes as parameter a (an integer or a float) and b (a positive integer), and which returns the value of ab test your function with a few simple values. type calculation 407 bounded loops"><header class="ex-card-header"><div class="ex-card-title"><span class="ex-num">Bounded Loops <span class="ex-num-n">#8</span></span><span class="ex-id">id #407</span></div><div class="ex-tags-row"><span class="ex-tag" data-tag="type">type</span><span class="ex-tag" data-tag="calculation">calculation</span></div></header><div class="ex-card-body"><p>Write in Python a function power, using a bounded loop, which takes as parameter a (an integer or a float) and b (a positive integer), and which returns the value of ab
Test your function with a few simple values.</p></div></article>
<article class="ex-card" data-cat="bounded-loops" data-tags="type calculation" data-id="408" data-search="copy and complete the three codes below in the spaces provided so that they each display all the even integers from 4 to 22 inclusive. for i in range(...,...,...): print(...) value = ... for i in range(10): print(value) value += ... =for i in range(10): print(... + ... * ...) type calculation 408 bounded loops"><header class="ex-card-header"><div class="ex-card-title"><span class="ex-num">Bounded Loops <span class="ex-num-n">#9</span></span><span class="ex-id">id #408</span></div><div class="ex-tags-row"><span class="ex-tag" data-tag="type">type</span><span class="ex-tag" data-tag="calculation">calculation</span></div></header><div class="ex-card-body"><p>Copy and complete the three codes below in the spaces provided so that they each display all the even integers from 4 to 22 inclusive.</p>
<p>for i in range(...,...,...):
    print(...)
value = ...
for i in range(10):
    print(value)
    value += ...
=for i in range(10):
    print(... + ... * ...)</p><pre><code class="language-python">for i in range(...,...,...):
    print(...)</code></pre><pre><code class="language-python">value = ...
for i in range(10):
    print(value)
    value += ...</code></pre><pre><code class="language-python">=for i in range(10):
    print(... + ... * ...)</code></pre></div></article>
<article class="ex-card" data-cat="bounded-loops" data-tags="code" data-id="409" data-search="what result does the following function return when we type somme(4) in the console? def somme(n): s = 0 for i in range(n+1): s = s + i return s code 409 bounded loops"><header class="ex-card-header"><div class="ex-card-title"><span class="ex-num">Bounded Loops <span class="ex-num-n">#10</span></span><span class="ex-id">id #409</span></div><div class="ex-tags-row"><span class="ex-tag" data-tag="code">code</span></div></header><div class="ex-card-body"><p>What result does the following function return when we type somme(4) in the console?</p>
<p>def somme(n):
    s = 0
    for i in range(n+1):
        s = s + i
    return s</p><pre><code class="language-python">def somme(n):
    s = 0
    for i in range(n+1):
        s = s + i
    return s</code></pre></div></article>
<article class="ex-card" data-cat="bounded-loops" data-tags="code" data-id="410" data-search="type the following instructions in a code cell, then write the displayed result. a, b = 5, 9 a + b explain what the instruction a, b = 5, 9 does code 410 bounded loops"><header class="ex-card-header"><div class="ex-card-title"><span class="ex-num">Bounded Loops <span class="ex-num-n">#11</span></span><span class="ex-id">id #410</span></div><div class="ex-tags-row"><span class="ex-tag" data-tag="code">code</span></div></header><div class="ex-card-body"><p>Type the following instructions in a code cell, then write the displayed result.
a, b = 5, 9
a + b
Explain what the instruction a, b = 5, 9 does</p><pre><code class="language-python">a, b = 5, 9
a + b</code></pre></div></article>
<article class="ex-card" data-cat="bounded-loops" data-tags="code" data-id="411" data-search="type the following instructions in a code cell: x = 4 x = x + 6 x = x ** 2 print(x) what is the value of the variable displayed by the last instruction? write in a code cell a two-line script that computes and displays in a single instruction the value from the previous step. code 411 bounded loops"><header class="ex-card-header"><div class="ex-card-title"><span class="ex-num">Bounded Loops <span class="ex-num-n">#12</span></span><span class="ex-id">id #411</span></div><div class="ex-tags-row"><span class="ex-tag" data-tag="code">code</span></div></header><div class="ex-card-body"><p>Type the following instructions in a code cell:</p>
<p>x = 4
x = x + 6
x = x ** 2
print(x)
What is the value of the variable displayed by the last instruction?
Write in a code cell a two-line script that computes and displays in a single instruction the value from the previous step.</p><pre><code class="language-python">x = 4
x = x + 6
x = x ** 2
print(x)</code></pre></div></article>
<article class="ex-card" data-cat="bounded-loops" data-tags="code" data-id="412" data-search="copy the following instructions into a code cell and write the value of the variable compteur displayed in each case: count = 0 count = count + 1 print(count) count = 0 count += 1 print(count) what can you say about the two instructions count = count + 1 and count += 1 code 412 bounded loops"><header class="ex-card-header"><div class="ex-card-title"><span class="ex-num">Bounded Loops <span class="ex-num-n">#13</span></span><span class="ex-id">id #412</span></div><div class="ex-tags-row"><span class="ex-tag" data-tag="code">code</span></div></header><div class="ex-card-body"><p>Copy the following instructions into a code cell and write the value of the variable compteur displayed in each case:</p>
<p>count = 0
count = count + 1
print(count)
count = 0
count += 1
print(count)</p>
<p>What can you say about the two instructions count = count + 1 and count += 1</p><pre><code class="language-python">count = 0
count = count + 1
print(count)</code></pre><pre><code class="language-python">count = 0
count += 1
print(count)</code></pre></div></article>
<article class="ex-card" data-cat="bounded-loops" data-tags="code" data-id="413" data-search="assign the value 3 to a variable called x, then determine in a code cell the result of 2x³ – 3x² + 4x – 1 code 413 bounded loops"><header class="ex-card-header"><div class="ex-card-title"><span class="ex-num">Bounded Loops <span class="ex-num-n">#14</span></span><span class="ex-id">id #413</span></div><div class="ex-tags-row"><span class="ex-tag" data-tag="code">code</span></div></header><div class="ex-card-body"><p>Assign the value 3 to a variable called x, then determine in a code cell the result of 2x³ – 3x² + 4x – 1</p></div></article>
<article class="ex-card" data-cat="bounded-loops" data-tags="code" data-id="414" data-search="for each code, write the mathematical expression that represents the final value of the variable. consider the order of operations carefully! x = 10 x = x + 5 x = x * 2 value = 50 value = value * 3 value = value - 25 value = value / 5 amount = 64 amount = amount / 4 amount = amount ** 2 amount = amount - 100 amount = amount * 12 amount = amount + 3 code 414 bounded loops"><header class="ex-card-header"><div class="ex-card-title"><span class="ex-num">Bounded Loops <span class="ex-num-n">#15</span></span><span class="ex-id">id #414</span></div><div class="ex-tags-row"><span class="ex-tag" data-tag="code">code</span></div></header><div class="ex-card-body"><p>For each code, write the mathematical expression that represents the final value of the variable. Consider the order of operations carefully!</p>
<p>x = 10
x = x + 5
x = x * 2
value = 50
value = value * 3
value = value - 25
value = value / 5
amount = 64
amount = amount / 4
amount = amount ** 2
amount = amount - 100
amount = amount * 12
amount = amount + 3</p><pre><code class="language-python">x = 10
x = x + 5
x = x * 2</code></pre><pre><code class="language-python">value = 50
value = value * 3
value = value - 25
value = value / 5</code></pre><pre><code class="language-python">amount = 64
amount = amount / 4
amount = amount ** 2
amount = amount - 100
amount = amount * 12
amount = amount + 3</code></pre></div></article>
<article class="ex-card" data-cat="bounded-loops" data-tags="code" data-id="415" data-search="a swimming pool is 25 meters long, 10 meters wide, and 2 meters deep. build the code to calculate the volume of the pool. code 415 bounded loops"><header class="ex-card-header"><div class="ex-card-title"><span class="ex-num">Bounded Loops <span class="ex-num-n">#16</span></span><span class="ex-id">id #415</span></div><div class="ex-tags-row"><span class="ex-tag" data-tag="code">code</span></div></header><div class="ex-card-body"><p>A swimming pool is 25 meters long, 10 meters wide, and 2 meters deep. Build the code to calculate the volume of the pool.</p></div></article>
<article class="ex-card" data-cat="unbounded-loops" data-tags="type calculation" data-id="500" data-search="a car consumes 6.5 liters of fuel per 100 kilometers. create a code to compute how many liters are needed for a 450 km trip. type calculation 500 unbounded loops"><header class="ex-card-header"><div class="ex-card-title"><span class="ex-num">Unbounded Loops <span class="ex-num-n">#1</span></span><span class="ex-id">id #500</span></div><div class="ex-tags-row"><span class="ex-tag" data-tag="type">type</span><span class="ex-tag" data-tag="calculation">calculation</span></div></header><div class="ex-card-body"><p>A car consumes 6.5 liters of fuel per 100 kilometers. Create a code to compute how many liters are needed for a 450 km trip.</p></div></article>
<article class="ex-card" data-cat="unbounded-loops" data-tags="type calculation" data-id="501" data-search="we consider the following function: from random import randint def exercices(): return randint(1, 6) how many parameters does this function have? use this function ten times in your notebook by writing the instruction exercices(). write down the results obtained in a text cell. propose a real situation in which this function could be useful. modify the program of the function so that it simulates the toss of a perfectly balanced coin. what&#x27;s the use of the first line type calculation 501 unbounded loops"><header class="ex-card-header"><div class="ex-card-title"><span class="ex-num">Unbounded Loops <span class="ex-num-n">#2</span></span><span class="ex-id">id #501</span></div><div class="ex-tags-row"><span class="ex-tag" data-tag="type">type</span><span class="ex-tag" data-tag="calculation">calculation</span></div></header><div class="ex-card-body"><p>We consider the following function:</p>
<p>from random import randint
def exercices():
    return randint(1, 6)
How many parameters does this function have?
Use this function ten times in your notebook by writing the instruction exercices(). Write down the results obtained in a text cell.
Propose a real situation in which this function could be useful.
Modify the program of the function so that it simulates the toss of a perfectly balanced coin.
What's the use of the first line</p><pre><code class="language-python">from random import randint
def exercices():
    return randint(1, 6)</code></pre></div></article>
<article class="ex-card" data-cat="unbounded-loops" data-tags="type calculation" data-id="502" data-search="a student gets scores: 14, 9, 16, 18, 11 (out of 20). build the code to compute compute : the average grade the percentage this represents out of 20 (on 100%) type calculation 502 unbounded loops"><header class="ex-card-header"><div class="ex-card-title"><span class="ex-num">Unbounded Loops <span class="ex-num-n">#3</span></span><span class="ex-id">id #502</span></div><div class="ex-tags-row"><span class="ex-tag" data-tag="type">type</span><span class="ex-tag" data-tag="calculation">calculation</span></div></header><div class="ex-card-body"><p>A student gets scores: 14, 9, 16, 18, 11 (out of 20). Build the code to compute compute :</p>
<p>the average grade
the percentage this represents out of 20 (on 100%)</p></div></article>
<article class="ex-card" data-cat="unbounded-loops" data-tags="type calculation" data-id="503" data-search="write in python a function piece that takes x as a parameter and returns the image of x under the function f defined as: test your function with a few simple values. type calculation 503 unbounded loops"><header class="ex-card-header"><div class="ex-card-title"><span class="ex-num">Unbounded Loops <span class="ex-num-n">#4</span></span><span class="ex-id">id #503</span></div><div class="ex-tags-row"><span class="ex-tag" data-tag="type">type</span><span class="ex-tag" data-tag="calculation">calculation</span></div></header><div class="ex-card-body"><p>Write in Python a function piece that takes x as a parameter and returns the image of x under the function f defined as:
Test your function with a few simple values.</p></div></article>
<article class="ex-card" data-cat="unbounded-loops" data-tags="type calculation" data-id="504" data-search="build a tracing table of the following code. balance_in_dollars = 25 snack_price_in_dollars = 4 drink_price_in_dollars = 3 balance_in_dollars = balance_in_dollars - 2 * snack_price_in_dollars balance_in_dollars = balance_in_dollars - 3 * drink_price_in_dollars refill_in_dollars = 10 balance_in_dollars = balance_in_dollars + refill_in_dollars print(balance_in_dollars) explain in a few words what is this code doing write the code and run it to verify your results type calculation 504 unbounded loops"><header class="ex-card-header"><div class="ex-card-title"><span class="ex-num">Unbounded Loops <span class="ex-num-n">#5</span></span><span class="ex-id">id #504</span></div><div class="ex-tags-row"><span class="ex-tag" data-tag="type">type</span><span class="ex-tag" data-tag="calculation">calculation</span></div></header><div class="ex-card-body"><p>Build a tracing table of the following code.
balance_in_dollars = 25
snack_price_in_dollars = 4
drink_price_in_dollars = 3
balance_in_dollars = balance_in_dollars - 2 * snack_price_in_dollars
balance_in_dollars = balance_in_dollars - 3 * drink_price_in_dollars
refill_in_dollars = 10
balance_in_dollars = balance_in_dollars + refill_in_dollars
print(balance_in_dollars)
Explain in a few words what is this code doing
Write the code and run it to verify your results</p><pre><code class="language-python">balance_in_dollars = 25
snack_price_in_dollars = 4
drink_price_in_dollars = 3
balance_in_dollars = balance_in_dollars - 2 * snack_price_in_dollars
balance_in_dollars = balance_in_dollars - 3 * drink_price_in_dollars
refill_in_dollars = 10
balance_in_dollars = balance_in_dollars + refill_in_dollars
print(balance_in_dollars)</code></pre></div></article>
<article class="ex-card" data-cat="unbounded-loops" data-tags="type calculation" data-id="505" data-search="build a tracing table of the following code. step_height_cm = 18 steps_climbed = 200 total_height_cm = step_height_cm * steps_climbed steps_down = 40 total_height_cm = total_height_cm - steps_down * step_height_cm floor_height_cm = 400 floors_climbed = total_height_cm // floor_height_cm remaining_height_cm = total_height_cm % floor_height_cm print(total_height_cm, floors_climbed, remaining_height_cm) explain in a few words what is this code doing write the code and run it to verify your results type calculation 505 unbounded loops"><header class="ex-card-header"><div class="ex-card-title"><span class="ex-num">Unbounded Loops <span class="ex-num-n">#6</span></span><span class="ex-id">id #505</span></div><div class="ex-tags-row"><span class="ex-tag" data-tag="type">type</span><span class="ex-tag" data-tag="calculation">calculation</span></div></header><div class="ex-card-body"><p>Build a tracing table of the following code.
step_height_cm = 18
steps_climbed = 200
total_height_cm = step_height_cm * steps_climbed
steps_down = 40
total_height_cm = total_height_cm - steps_down * step_height_cm
floor_height_cm = 400
floors_climbed = total_height_cm // floor_height_cm
remaining_height_cm = total_height_cm % floor_height_cm</p>
<p>print(total_height_cm, floors_climbed, remaining_height_cm)
Explain in a few words what is this code doing
Write the code and run it to verify your results</p><pre><code class="language-python">step_height_cm = 18
steps_climbed = 200
total_height_cm = step_height_cm * steps_climbed
steps_down = 40
total_height_cm = total_height_cm - steps_down * step_height_cm
floor_height_cm = 400
floors_climbed = total_height_cm // floor_height_cm
remaining_height_cm = total_height_cm % floor_height_cm

print(total_height_cm, floors_climbed, remaining_height_cm)</code></pre></div></article>
</div>
<div class="ex-empty" id="ex-empty" hidden>
  <p>No exercise matches your filters. Try removing a tag or clearing the search.</p>
</div>