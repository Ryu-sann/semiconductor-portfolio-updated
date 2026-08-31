# Career Exploration Award — Reflection

*Ryunosuke Tago*

---

## Goals

At the start of this award period, I set out to build three portfolio
projects analyzing real semiconductor fab sensor data well enough to discuss
them credibly with a semiconductor employer, write two formal analysis
reports that translated that work into recommendations a process engineer
could actually act on, conduct at least five informational interviews with
people in semiconductor yield, process, data, and equipment roles, and come
out of the term with a working understanding of what these jobs require day
to day — not what a job posting says, but what the work actually feels like.

## What

Over the course of this award I worked through the full curriculum — Python,
pandas, NumPy, statistics, and visualization — built and ran three analyses
on the UCI SECOM dataset (1,567 production units, 590 in-line sensors from a
real semiconductor fab), wrote two formal analysis reports connecting those
results to engineering recommendations, and conducted the informational
interviews with people working in semiconductor yield, process, data, and
equipment roles. I also took one overnight site-visit trip, a round-trip
between Osaka and Okayama, covered by the award's travel budget.

Two moments from the technical work stood out, and they sit at opposite ends
of how the work felt.

The harder one came first. In Project 1, a random forest trained to predict
manufacturing defects reached 93.4% accuracy at its default decision
threshold — while catching exactly zero real defects. It had simply learned
to predict "pass" for every unit, which happens to match the dataset's
built-in 93.4% pass rate almost exactly. That was the moment "high accuracy
= good model" stopped being something I could take for granted. Getting past
it meant moving the decision threshold by hand and reporting the less
flattering, more honest numbers instead: a ROC-AUC of 0.771, and a precision
of just 0.17 at 65% recall — roughly five false alarms for every real defect
the model actually caught.

The more rewarding one came later, in Project 3. I ranked all 442 sensors by
four independent methods — correlation, a t-test, random-forest importance,
and permutation importance. Between the four, their top-15 lists named 43
different sensors combined, which is close to no agreement at all. But two
sensors, sensor_59 and sensor_103, showed up in the top three under every
single method. Finding that one small, stable signal sitting inside all that
disagreement was the moment the work stopped feeling like running scripts
and started feeling like I had actually found something real.

The two career competency areas I'd point to as developing the most are
**Critical Thinking** and **Technology**. Critical Thinking, because the real
skill this term built wasn't running a model — it was learning to distrust a
result until I'd checked it: catching that screening sensors before
splitting the data would leak test information into training, refusing to
accept 93.4% accuracy at face value, and treating any single ranking
method's output as a hypothesis rather than an answer. Technology, because I
went from never having built a real analysis pipeline to writing and
debugging one — pandas, scikit-learn, scipy — that had to hold up against
messy, imbalanced, real production data instead of a clean textbook example.

## So What

Yes, I see real value in this kind of work, but it's narrower and more
specific than "data science is useful." I now think it's valuable exactly at
the point where it's uncomfortable — where a number that looks good (93.4%
accuracy) turns out to be worthless, and someone has to say so before it
gets near a real production line. That isn't purely a technical skill; it's
closer to intellectual honesty applied to a spreadsheet, and I don't think I
understood that distinction before sitting with a model that was silently,
confidently wrong.

That's also the worldview shift, narrower than "everything changed" but
real: I used to treat a model's reported accuracy as roughly equivalent to
its usefulness. I don't anymore, for this kind of imbalanced-outcome problem
or for any claim built on a single summary number.

The hardest part was living with the Project 1 result long enough to fix it
properly instead of moving past it — it's uncomfortable to build something,
watch it score well, and then have to prove to yourself the good score means
nothing. The most satisfying part was the opposite motion: taking four
disagreeing ranking methods in Project 3 and finding the two sensors that
survived all of them. Both taught the same lesson from different
directions — a clean-looking number isn't trustworthy until it's been
checked against something else.

## Now What

Going in, I expected a good model to be one with high accuracy, and I
expected the hard part of the term to be building the models. What actually
turned out to be hard was deciding how to judge whether a result was any
good in the first place. I hadn't considered that on imbalanced data a model
can score 93.4% by doing nothing at all, or that the evaluation metric
itself has to be interrogated before any result can be trusted. That the
real difficulty would be epistemic rather than technical wasn't something I
expected starting out.

A related surprise was where the useful information in Project 3 actually
came from. I expected one good ranking method to exist and to trust its
output. Instead, the reliable finding — sensor_59 and sensor_103 — only
showed up in the *disagreement* between four methods. The insight was in the
comparison, not in any single method.

Combining the technical work with the informational interviews changed how
I picture a yield or process engineer's actual day-to-day: less about
running one clean model and getting one clean answer, more about exactly
the kind of judgment call I hit in Project 1 — deciding what to trust, and
being willing to set aside a number that looks good but isn't.

The clearest success of the term was the sensor_59/sensor_103 finding — a
small, reproducible result that held up under real scrutiny. The clearest
disappointment was less a failure than a humbling: realizing partway through
Project 1 that a result I'd already half-trusted was worthless. What I
learned from it is now a habit — check what a metric would say about the
laziest possible baseline before trusting what it says about a real model.

What makes sense next is applying that habit somewhere higher-stakes than a
class dataset: finish personalizing the three `CONCLUSIONS.md` files in my
own words, follow up with the interview contacts on the specific questions
this experience raised, and look for an internship or research opportunity
where I can find out whether this kind of careful, skeptical data work is
something I want to keep doing, not just something I turned out to be good
at for one term.

