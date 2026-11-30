import os
import time
import schedule

from shared.scheduling.schedule_manager import start_daily_schedules
from shared.logging.logs import log


def daily_task_loop(task_function):
    """Maintains continuous execution of automation (generates new schedules every day).
    Função start_daily_schedules permite mudar os horários diários
    """
    print("🚀 Loop de tarefas iniciado. Pressione CTRL+C ou crie 'parar.txt' para encerrar.")
    start_daily_schedules(task_function)
    schedule.every().day.at("00:02").do(start_daily_schedules).tag("regenerate_hours")

    try:
        while True:
            caminho_parar = os.path.join(os.path.dirname(__file__), "parar.txt")
            if os.path.exists(caminho_parar):
                print("🛑 Arquivo de parada detectado. Encerrando...")
                log("All_in_one", "ENCERRADO", "Encerrado via arquivo parar.txt")
                log("daily_task_loop", "ENCERRADO", "Encerrado via arquivo parar.txt")
                break
            schedule.run_pending()
            time.sleep(30)

    except KeyboardInterrupt:
        print("\n🛑 Execução interrompida manualmente (CTRL+C).")
        log("All_in_one", "ENCERRADO", "Execução interrompida manualmente")
        log("daily_task_loop", "ENCERRADO", "Execução interrompida manualmente")



def daily_task_in_range_of_days(task_function, date_start, date_end):
    
    current_day = time.localtime().tm_mday 
    if date_start <= current_day <= date_end:
        daily_task_loop(task_function)

        print(f"⏳ Hoje é dia {current_day}. A execução está programada para os dias {date_start} a {date_end}.")
        log("All_in_one", "INFO", f"Hoje é dia {current_day}. A execução está programada para os dias {date_start} a {date_end}.")


    else:
        print(f"⏳ Hoje é dia {current_day}. A execução não está programada para os dias {date_start} a {date_end}.")
        log("All_in_one", "INFO", f"Hoje é dia {current_day}. A execução não está programada para os dias {date_start} a {date_end}.")



datatime_day_now = time.localtime().tm_mday
datatime_month_now = time.localtime().tm_mon]

start_ = 1  # Dia inicial do mês para execução
end_ = 31   # Dia final do mês para execução

daily_task_in_range_of_days(print(15), start_, end_)  # Executa todos os dias do mês
