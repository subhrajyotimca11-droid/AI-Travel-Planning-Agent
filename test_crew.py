import sys
import signal
from dotenv import load_dotenv
load_dotenv()

print("🔧 Testing CrewAI Setup...")

# Test 1: Import
try:
    from crew import TravelPlanningCrew
    print("✅ Crew import successful")
except Exception as e:
    print(f"❌ Crew import failed: {e}")
    import traceback
    traceback.print_exc()
    exit(1)

# Test 2: Create crew instance
try:
    crew = TravelPlanningCrew(
        destination="Bali",
        num_days=3,
        travel_theme="🏖️ Beach & Relaxation",
        activity_preferences="beach, relaxation, food",
        budget="💰 Budget",
        hotel_rating="⭐⭐⭐ 3-Star"
    )
    print("✅ Crew instance created successfully")
except Exception as e:
    print(f"❌ Crew instance creation failed: {e}")
    import traceback
    traceback.print_exc()
    exit(1)

# Test 3: Run crew (with timeout)


class TimeoutException(Exception):
    pass


def timeout_handler(signum, frame):
    raise TimeoutException("Test timed out after 60 seconds")


# Set timeout to 60 seconds
signal.signal(signal.SIGALRM, timeout_handler)
signal.alarm(60)

try:
    print("⏳ Running CrewAI (this may take a minute)...")
    result = crew.run()
    signal.alarm(0)  # Disable the alarm

    print("\n" + "="*60)
    print("🎉 CREWAI TEST SUCCESSFUL!")
    print("="*60)

    print(f"\n📊 RESULT TYPE: {type(result)}")

    if hasattr(result, '__dict__'):
        print(f"\n📋 ATTRIBUTES: {list(result.__dict__.keys())}")

    if hasattr(result, 'tasks'):
        print(f"\n🔢 NUMBER OF TASKS: {len(result.tasks)}")
        for i, task in enumerate(result.tasks):
            print(f"\n   Task {i}:")
            if hasattr(task, 'agent') and hasattr(task.agent, 'role'):
                print(f"     Agent Role: {task.agent.role}")
            if hasattr(task, 'description'):
                print(f"     Description: {task.description[:100]}...")
            if hasattr(task, 'result'):
                result_text = str(task.result)
                print(f"     Result length: {len(result_text)} characters")
                print(f"     Preview: {result_text[:200]}...")

    elif isinstance(result, str):
        print(f"\n📝 STRING RESULT LENGTH: {len(result)} characters")
        print(f"\n🔍 PREVIEW (first 500 chars):")
        print("-" * 50)
        print(result[:500])
        print("-" * 50)

    else:
        print(f"\n📦 RAW RESULT: {result}")

except TimeoutException:
    print("\n⏰ TIMEOUT: CrewAI took too long to run (over 60 seconds)")
    print("This might be due to API delays or complex processing.")
    print("Try running with simpler parameters.")
    sys.exit(1)

except Exception as e:
    print(f"\n❌ CREWAI RUN FAILED: {e}")
    import traceback
    traceback.print_exc()
    sys.exit(1)

print("\n✅ All tests completed!")
print("\n🎯 Next steps:")
print("1. Check if results were generated above")
print("2. If successful, run: streamlit run app.py")
print("3. If failed, check the error messages above")
