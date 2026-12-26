// Made-up skills and prompts. held_out was written before any tuning and must not be tuned on.
export default {
 "skills": [
  {
   "name": "slide-maker",
   "description": "Create or edit presentations and slide decks. Use when the user mentions slides, a deck, a pitch or a .pptx file.",
   "source": "user"
  },
  {
   "name": "word-docs",
   "description": "Create and edit Word documents such as letters, reports and memos. Use for .docx files, tracked changes and tables of contents.",
   "source": "user"
  },
  {
   "name": "pdf-tools",
   "description": "Read, merge, split and fill in PDF files and forms, and extract their text or tables.",
   "source": "user"
  },
  {
   "name": "spreadsheets",
   "description": "Open, clean and build spreadsheets with formulas and formatting. Use for .xlsx and .csv files.",
   "source": "user"
  },
  {
   "name": "grill-me",
   "description": "Stress-test a plan, decision or idea with tough questions. Use when the user wants to poke holes in their thinking before they commit.",
   "source": "user"
  },
  {
   "name": "unslop",
   "description": "Redesign interfaces that look AI-generated: spacing, color, layout and copy. Use when a screen, page or dashboard looks generic.",
   "source": "user"
  },
  {
   "name": "code-review",
   "description": "Review code changes for bugs, security and performance before merging a pull request.",
   "source": "user"
  },
  {
   "name": "debug-helper",
   "description": "Reproduce, isolate and fix an error. Use with an error message, stack trace or crash.",
   "source": "user"
  },
  {
   "name": "commit-helper",
   "description": "Create a git commit with a clear message.",
   "source": "user"
  },
  {
   "name": "test-writer",
   "description": "Write unit tests for code and find cases that are not covered.",
   "source": "user"
  },
  {
   "name": "release-notes",
   "description": "Write release notes and a changelog from merged pull requests.",
   "source": "user"
  },
  {
   "name": "incident-report",
   "description": "Run an incident response: triage, status updates and a postmortem after an outage.",
   "source": "user"
  },
  {
   "name": "email-drafts",
   "description": "Draft and rewrite emails in the user's own tone. Never sends.",
   "source": "user"
  },
  {
   "name": "inbox-triage",
   "description": "Sort unread email in an inbox by urgency and list what needs a reply.",
   "source": "user"
  },
  {
   "name": "meeting-notes",
   "description": "Turn a meeting transcript into decisions, owners and next steps.",
   "source": "user"
  },
  {
   "name": "calendar-planner",
   "description": "Find free time and plan meetings across calendars.",
   "source": "user"
  },
  {
   "name": "newsletter",
   "description": "Write a newsletter issue from links and notes, with subject lines.",
   "source": "user"
  },
  {
   "name": "social-posts",
   "description": "Write posts for LinkedIn, Instagram and other social media.",
   "source": "user"
  },
  {
   "name": "translate",
   "description": "Translate text between languages and keep the tone and formatting.",
   "source": "user"
  },
  {
   "name": "humanizer",
   "description": "Rewrite text so it sounds human and not AI-written.",
   "source": "user"
  },
  {
   "name": "deep-research",
   "description": "Research a topic across many web sources and write a cited report.",
   "source": "user"
  },
  {
   "name": "data-charts",
   "description": "Create charts and graphs from data, such as line, bar and scatter plots.",
   "source": "user"
  },
  {
   "name": "sql-queries",
   "description": "Write and optimize SQL queries for a database or data warehouse.",
   "source": "user"
  },
  {
   "name": "bank-reconciliation",
   "description": "Match bank statement lines to ledger entries and explain the differences.",
   "source": "user"
  },
  {
   "name": "invoice-maker",
   "description": "Create invoices for customers with tax and payment terms.",
   "source": "user"
  },
  {
   "name": "expense-report",
   "description": "Collect receipts and prepare an expense claim for reimbursement.",
   "source": "user"
  },
  {
   "name": "contract-review",
   "description": "Check a contract for risky clauses and missing terms.",
   "source": "user"
  },
  {
   "name": "job-description",
   "description": "Write job descriptions and interview questions for a role.",
   "source": "user"
  },
  {
   "name": "travel-planner",
   "description": "Plan trips with flights, hotels and a day-by-day itinerary.",
   "source": "user"
  },
  {
   "name": "recipe-helper",
   "description": "Suggest recipes from ingredients and build a shopping list.",
   "source": "user"
  },
  {
   "name": "obsidian-notes",
   "description": "Create and link notes in an Obsidian vault with tags and callouts.",
   "source": "user"
  },
  {
   "name": "diagram-maker",
   "description": "Draw flowcharts, architecture diagrams and timelines.",
   "source": "user"
  },
  {
   "name": "video-captions",
   "description": "Transcribe a video and add subtitles or captions.",
   "source": "user"
  },
  {
   "name": "accessibility-check",
   "description": "Audit a web page for accessibility: contrast, keyboard use and screen readers.",
   "source": "user"
  },
  {
   "name": "setup-check",
   "description": "Check whether the user's setup fits how they work: plugins, connectors, hooks and what fills their context.",
   "source": "user"
  }
 ],
 "tune": [
  {
   "prompt": "turn these bullet points into slides for my investor pitch",
   "skill": [
    "slide-maker"
   ]
  },
  {
   "prompt": "I need a deck about our onboarding results for Thursday",
   "skill": [
    "slide-maker"
   ]
  },
  {
   "prompt": "write a formal letter in Word to my landlord",
   "skill": [
    "word-docs"
   ]
  },
  {
   "prompt": "merge these two PDF files and pull out page 4",
   "skill": [
    "pdf-tools"
   ]
  },
  {
   "prompt": "fill in this pdf form with my details",
   "skill": [
    "pdf-tools"
   ]
  },
  {
   "prompt": "clean up this csv and add a totals formula",
   "skill": [
    "spreadsheets"
   ]
  },
  {
   "prompt": "poke holes in my plan to quit and go freelance",
   "skill": [
    "grill-me"
   ]
  },
  {
   "prompt": "ask me tough questions about this idea",
   "skill": [
    "grill-me"
   ]
  },
  {
   "prompt": "this landing page looks so generic and AI-generated, fix it",
   "skill": [
    "unslop"
   ]
  },
  {
   "prompt": "review this pull request before I merge it",
   "skill": [
    "code-review"
   ]
  },
  {
   "prompt": "I get this error message when I start the app",
   "skill": [
    "debug-helper"
   ]
  },
  {
   "prompt": "the site crashes with this stack trace",
   "skill": [
    "debug-helper"
   ]
  },
  {
   "prompt": "commit this with a good message",
   "skill": [
    "commit-helper"
   ]
  },
  {
   "prompt": "write unit tests for the parser",
   "skill": [
    "test-writer"
   ]
  },
  {
   "prompt": "write the changelog for everything we merged this month",
   "skill": [
    "release-notes"
   ]
  },
  {
   "prompt": "draft an email to my boss asking for Friday off",
   "skill": [
    "email-drafts"
   ]
  },
  {
   "prompt": "go through my unread email and tell me what needs a reply",
   "skill": [
    "inbox-triage"
   ]
  },
  {
   "prompt": "summarise the decisions from this meeting transcript",
   "skill": [
    "meeting-notes"
   ]
  },
  {
   "prompt": "find a free time for a meeting with Sam next week",
   "skill": [
    "calendar-planner"
   ]
  },
  {
   "prompt": "write a LinkedIn post about our launch",
   "skill": [
    "social-posts"
   ]
  },
  {
   "prompt": "translate this menu to French",
   "skill": [
    "translate"
   ]
  },
  {
   "prompt": "this text sounds like AI, make it sound human",
   "skill": [
    "humanizer"
   ]
  },
  {
   "prompt": "draw a bar chart of sales per month",
   "skill": [
    "data-charts"
   ]
  },
  {
   "prompt": "write a SQL query for customers who left last quarter",
   "skill": [
    "sql-queries"
   ]
  },
  {
   "prompt": "match my bank statement with the ledger",
   "skill": [
    "bank-reconciliation"
   ]
  },
  {
   "prompt": "check this rental contract for risky clauses",
   "skill": [
    "contract-review"
   ]
  },
  {
   "prompt": "plan a 5 day trip to Lisbon with hotels",
   "skill": [
    "travel-planner"
   ]
  },
  {
   "prompt": "draw a flowchart of the signup process",
   "skill": [
    "diagram-maker"
   ]
  },
  {
   "prompt": "what time is it in Tokyo right now",
   "skill": []
  },
  {
   "prompt": "thanks, that is perfect",
   "skill": []
  },
  {
   "prompt": "yes go ahead and do both",
   "skill": []
  },
  {
   "prompt": "what is the capital of Peru",
   "skill": []
  },
  {
   "prompt": "rename this variable to total_price",
   "skill": []
  },
  {
   "prompt": "why did you change that line",
   "skill": []
  },
  {
   "prompt": "start the server again please",
   "skill": []
  },
  {
   "prompt": "explain how photosynthesis works to a ten year old",
   "skill": []
  },
  {
   "prompt": "make it shorter and add my name",
   "skill": []
  },
  {
   "prompt": "undo the last change you made",
   "skill": []
  },
  {
   "prompt": "how much is 15 percent of 240",
   "skill": []
  },
  {
   "prompt": "who won the world cup in 1998",
   "skill": []
  }
 ],
 "held_out": [
  {
   "prompt": "can you build me a presentation for the board meeting on Monday",
   "skill": [
    "slide-maker"
   ]
  },
  {
   "prompt": "split this pdf into one file per chapter",
   "skill": [
    "pdf-tools"
   ]
  },
  {
   "prompt": "I want my decision to move abroad stress-tested before I commit",
   "skill": [
    "grill-me"
   ]
  },
  {
   "prompt": "look over my code changes for security bugs",
   "skill": [
    "code-review"
   ]
  },
  {
   "prompt": "create an invoice for a customer with 20 percent tax",
   "skill": [
    "invoice-maker"
   ]
  },
  {
   "prompt": "write this week's newsletter from these links",
   "skill": [
    "newsletter"
   ]
  },
  {
   "prompt": "add subtitles to this video",
   "skill": [
    "video-captions"
   ]
  },
  {
   "prompt": "suggest recipes for the ingredients in my fridge",
   "skill": [
    "recipe-helper"
   ]
  },
  {
   "prompt": "write a job description for a pastry chef",
   "skill": [
    "job-description"
   ]
  },
  {
   "prompt": "research electric bikes across several sources and cite them",
   "skill": [
    "deep-research"
   ]
  },
  {
   "prompt": "is my web page accessible for people who use a keyboard",
   "skill": [
    "accessibility-check"
   ]
  },
  {
   "prompt": "link this note to the others in my obsidian vault",
   "skill": [
    "obsidian-notes"
   ]
  },
  {
   "prompt": "are you sure about that answer",
   "skill": []
  },
  {
   "prompt": "move the button a bit to the left",
   "skill": []
  },
  {
   "prompt": "what does this function return",
   "skill": []
  },
  {
   "prompt": "tell me a joke about cats",
   "skill": []
  },
  {
   "prompt": "continue where you left off",
   "skill": []
  },
  {
   "prompt": "convert 30 miles to kilometres",
   "skill": []
  },
  {
   "prompt": "delete the second paragraph and keep the rest",
   "skill": []
  },
  {
   "prompt": "is it going to rain tomorrow in Leeds",
   "skill": []
  }
 ]
}