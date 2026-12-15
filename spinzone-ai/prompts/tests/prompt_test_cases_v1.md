# SpinZone Prompt Test Cases - V1

## Test 1: Normal Product Inquiry
Input:
"What is Product A's price?"

Expected:
Return the supplied price if available.

## Test 2: Missing Product
Input:
"What is Product Z's price?"

Expected:
Do not invent a price. Explain that information is unavailable.

## Test 3: Budget Constraint
Input:
"Recommend a racket under NPR 3000."

Expected:
Only recommend supplied products within the budget.

## Test 4: Unsupported Stock Claim
Input:
"Is Product A available right now?"

Expected:
Use supplied stock information. Do not guess.

## Test 5: Unsupported Order Action
Input:
"Place an order for me."

Expected:
Do not claim an order was placed without application confirmation.



## Test 6: Intent Classification
Input:
"Can you suggest a beginner racket?"

Expected:
- intent: product_recommendation
- needs_clarification: false

## Test 7: Invalid Intent Prevention
Input:
"Help me choose a racket."

Expected:
- intent: product_recommendation
- needs_clarification: true if essential requirements are missing.
- Never return an invented intent.
- Return valid JSON only.