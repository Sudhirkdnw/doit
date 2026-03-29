# from django.shortcuts import render

# from rest_framework.decorators import api_view
# from rest_framework.response import Response
# from groq import Groq
# import os
# import json

# from execution.service import execute_task
# # ✅ Use environment variable
# client = Groq(api_key=os.getenv("GROQ_API_KEY"))


# @api_view(['POST'])
# def process_command(request):
#     user_input = request.data.get('input')

#     if not user_input:
#         return Response({"error": "No input provided"}, status=400)

#     # 1️⃣ Intent Detection
#     intent_prompt = f"""
#     Extract intent and details from: {user_input}

#     Return ONLY valid JSON:
#     {{
#       "intent": "",
#       "time": "",
#       "task": ""
#     }}
#     """

#     try:
#         intent_response = client.chat.completions.create(
#             model="llama-3.3-70b-versatile",
#             messages=[
#                 {"role": "user", "content": intent_prompt}
#             ]
#         )

#         raw_intent = intent_response.choices[0].message.content

#         try:
#             intent_data = json.loads(raw_intent)
#         except:
#             intent_data = {"raw": raw_intent}

#     except Exception as e:
#         return Response({"error": str(e)}, status=500)

#     # 2️⃣ AI Planner
#     planner_prompt = f"""
#     You are an AI task planner.

#     User request:
#     {user_input}

#     Return ONLY a JSON array of steps.
#     """

#     try:
#         planner_response = client.chat.completions.create(
#             model="llama-3.3-70b-versatile",
#             messages=[
#                 {"role": "user", "content": planner_prompt}
#             ]
#         )

#         raw_plan = planner_response.choices[0].message.content

#         try:
#             plan = json.loads(raw_plan)
#         except:
#             plan = [raw_plan]

#     except Exception as e:
#         return Response({"error": str(e)}, status=500)

#     # 3️⃣ Final Response
#     # result = {
#     #     "input": user_input,
#     #     "intent": intent_data,
#     #     "plan": plan,
#     #     "status": "executed"
#     # }
#     actions = execute_task(plan, intent_data)

#     result = {
#     "input": user_input,
#     "intent": intent_data,
#     "plan": plan,
#     "actions": actions,
#     "status": "executed"
# }

#     return Response(result)


from rest_framework.decorators import api_view
from rest_framework.response import Response
from groq import Groq
import os
import json

from execution.service import execute_task

client = Groq(api_key=os.getenv("GROQ_API_KEY"))


@api_view(['POST'])
def process_command(request):
    user_input = request.data.get('input')

    if not user_input:
        return Response({"error": "No input provided"}, status=400)

    # 🔹 INTENT
    intent_prompt = f"""
    Extract intent and details from: {user_input}

    Return ONLY pure JSON.
    No markdown. No explanation.

    Format:
    {{
    "intent": "",
    "time": "",
    "task": ""
    }}
    """

    try:
        intent_res = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[{"role": "user", "content": intent_prompt}]
        )

        raw_intent = intent_res.choices[0].message.content

        try:
            intent_data = json.loads(raw_intent)
        except:
            intent_data = {"raw": raw_intent}

    except Exception as e:
        return Response({"error": str(e)}, status=500)

    # 🔹 PLANNER
    planner_prompt = f"""
    Break this task into steps:

    {user_input}

    Return ONLY JSON array.
    """

    try:
        planner_res = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[{"role": "user", "content": planner_prompt}]
        )

        raw_plan = planner_res.choices[0].message.content

        try:
            plan = json.loads(raw_plan)
        except:
            plan = [raw_plan]

    except Exception as e:
        return Response({"error": str(e)}, status=500)

    # 🔹 EXECUTION
    actions = execute_task(plan, intent_data)

    # 🔹 FINAL RESPONSE
    return Response({
        "input": user_input,
        "intent": intent_data,
        "plan": plan,
        "actions": actions,
        "status": "success"
    })