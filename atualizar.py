from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import Select
from selenium.common.exceptions import StaleElementReferenceException, TimeoutException, NoSuchElementException
from selenium.webdriver.common.keys import Keys

from datetime import date
import calendar
from time import sleep
import pyautogui


edge = webdriver.Edge()

email = "Ti Eduardo"
senha = "try6*Alk"

def safe_find(by, value, click=False, timeout=15):

    for attempt in range(3): 
        try:
            elem = WebDriverWait(edge, timeout).until(
                EC.presence_of_element_located((by, value))
            )
            if click:
                WebDriverWait(edge, timeout).until(
                    EC.element_to_be_clickable((by, value))
                )
                elem.click()
            return elem
        except (StaleElementReferenceException, TimeoutException, NoSuchElementException):
            print(f"Tentando novamente localizar: {value}")
            sleep(1)
    raise Exception(f"Falha ao localizar elemento: {value}")

def safe_select(by, value, visible_text):

    elem = safe_find(by, value)
    Select(elem).select_by_visible_text(visible_text)

def primeiro_dia(mes_atual, ano_atual):
    dataDe = safe_find(By.ID, "data_cadastro_de")
    dataDe.clear()
    dataDe.send_keys(f"01/{mes_atual}/{ano_atual}")
    dataDe.send_keys(Keys.ENTER)

 


def rodar_rotina(edge):
    wait = WebDriverWait(edge, 10)
    edge.get("https://crmfgts.app/relatorio_ranking_tv.php")
    pyautogui.press('f11')

    botoes = WebDriverWait(edge, 10).until(EC.presence_of_all_elements_located((By.CLASS_NAME, "form-control")))
    
    clickLogin = safe_find(By.NAME, "enviar")
    botoes[0].send_keys(email)
    botoes[1].send_keys(senha)
    clickLogin.click()
    sleep(1)
    edge.get("https://crmfgts.app/relatorio_ranking_tv.php")

    while True:
        try:
            ano_atual = date.today().year
            mes_atual = date.today().month
            ultimo_dia = calendar.monthrange(ano_atual, mes_atual)[1]
            print(f"\nRodando rotina — mês {mes_atual}/{ano_atual}, último dia {ultimo_dia}")


            safe_find(By.XPATH, "//a[@href='#collapseSearchProposal']", click=True)

            safe_find(By.ID, "btnLimparSearchBar", click=True)


            safe_select(By.ID, "searchTipoData", "data de pagamento ao cliente")
            safe_select(By.ID, "propostaTipoSearch", "CLT")

            status_btns = WebDriverWait(edge, 10).until(
                EC.presence_of_all_elements_located((By.CLASS_NAME, "multiselect"))
            )
            status_btns[1].click()
            sleep(1)
            safe_find(By.XPATH, "//label[contains(., 'CONCLUÍDO')]", click=True)

            dataDe = safe_find(By.ID, "data_cadastro_de")
            dataDe.clear()
            dataDe.send_keys(Keys.ENTER) 

            sleep(2)
            safe_find(By.ID, "pesquisarNomeCpfButton", click=True)
            tamanhoLista = safe_find(By.NAME, "tabelaRanking_length")
            Select(tamanhoLista).select_by_visible_text("25")

            edge.execute_script("window.scrollBy(0, 600);")

            
            sleep(300)
            
            edge.execute_script("window.scrollTo(0, 0);")
            safe_find(By.XPATH, "//a[@href='#collapseSearchProposal']", click=True)
            sleep(1)
            primeiro_dia(mes_atual, ano_atual)

            dataAte = safe_find(By.ID, "data_cadastro_ate")
            dataAte.clear()
            dataAte.send_keys(f"{ultimo_dia}/{mes_atual}/{ano_atual}")
            dataAte.send_keys(Keys.ENTER)
            sleep(1)


            safe_find(By.ID, "pesquisarNomeCpfButton", click=True)



            tamanhoLista = wait.until(
                EC.presence_of_element_located((By.NAME, "tabelaRanking_length"))
            )
            Select(tamanhoLista).select_by_visible_text("25")


            edge.execute_script("window.scrollBy(0, 600);")

            sleep(300)

            edge.execute_script("window.scrollTo(0, 0);")
            safe_find(By.XPATH, "//a[@href='#collapseSearchProposal']", click=True)
            sleep(1)


            print("✅ Rotina concluída, aguardando próxima execução...") 

        except Exception as e:
            print(f"⚠️ Erro durante execução: {e}")
            edge.refresh()
            continue


while True:
    try:
        rodar_rotina(edge)
    except Exception as e:
        print(f"Erro: {e}")
    finally:
        edge.quit() 
    sleep(10)