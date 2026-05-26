import pyautogui
import time
import subprocess  # Handles Proton VPN client and Docker commands
import re
import random      # Kept for architectural package consistency
import pytesseract
from PIL import Image
from temp_mails import Tenminemail_com, Anonymmail_net, Byom_de

class HoneygainAutomation:
    def __init__(self, coordinates=None, password="PoweredbySwap321#", device_name="Docker_Node_1", coupon_code="DEFAULT_COUPON"):
        """
        Initializes the streamlined Honeygain Automation pipeline.
        VPN cycles during blockages, drops connection on success, runs Docker continuously,
        and logs out/resets back to the register view once the fixed 5.5 MB milestone is verified via UI OCR.
        """
        pyautogui.FAILSAFE = True
        
        self.secure_password = password
        self.device_name = device_name
        self.coupon_code = coupon_code
        self.coupon_applied = False      # Tracks if coupon is written on the active page layout
        self.page_was_refreshed = False  # Track if a layout reset occurred
        self.container_name = "hg_node"  # Explicit container handle for background tracking
        
        # Fixed milestone value set exactly to 5.5 MB
        self.target_mb = 5.5
        
        default_coords = {
            "honeytab": (89, 57),
            "createaccBtn": (573, 152),
            "createaccEmailBox": (298, 448),
            "createaccfinalBtn": (311, 612),
            "terminalwindow": (1149, 521),
            "closepopupSave": (471, 142),
            "closecheckinboxPopUp": (100, 200),
            "error_pixel_x": 166,       
            "error_pixel_y_start": 410, 
            "error_pixel_y_end": 510,   
            "applyCouponBtn": (228, 434),
            
            # --- UI Coordinates for Post-Milestone Reset ---
            "profile_menu": (950, 45),       # Click to open dropdown menu inside the Honeygain dashboard
            "logout_btn": (950, 115),        # Click to process explicit account logout
            "goto_register_btn": (573, 152)  # Target coordinates to bring you back to the sign-up layout split
        }
        
        self.coords = coordinates if coordinates else default_coords

    def cycle_vpn(self):
        """Rotates IP via Proton VPN client when network overuse is caught."""
        print("\n🌐 [Proton VPN] Network Overuse confirmed. Rotating IP route...")
        try:
            print("[Proton VPN] Disconnecting active server line...")
            subprocess.run(["protonvpn", "disconnect"], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            time.sleep(3.0) 
            
            print("[Proton VPN] Connecting to fresh route...")
            subprocess.run(["protonvpn", "connect"], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            
            print("[Proton VPN] Fresh IP secured. Settling network adapters...")
            time.sleep(8.0) 
            return True
        except Exception as e:
            print(f"❌ [Proton VPN Error] Command failed: {e}")
            print("[Proton VPN] Falling back to traditional macro sleep delay...")
            time.sleep(45.0)
            return False

    def stop_vpn(self):
        """Explicitly shuts down VPN connection to restore standard network pathways."""
        print("\n🌐 [Proton VPN] Terminating VPN session for Docker launch...")
        try:
            subprocess.run(["protonvpn", "disconnect"], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            print("[Proton VPN] Disconnected successfully. Native connection restored.")
            time.sleep(5.0) # Settle interface adapter switching
            return True
        except Exception as e:
            print(f"⚠️ [Proton VPN] Disconnect instruction flagged warning: {e}")
            return False

    def is_network_overused(self):
        """Scans a vertical strip to find the crimson warning banner despite layout shifts."""
        x = self.coords.get("error_pixel_x", 166)
        y_start = self.coords.get("error_pixel_y_start", 410)
        y_end = self.coords.get("error_pixel_y_end", 510)
        
        print(f"[Pixel Engine] Scanning vertical strip at X:{x} from Y:{y_start} to Y:{y_end}...")
        
        try:
            screen = pyautogui.screenshot()
        except Exception as e:
            print(f"[Pixel Engine] Failed to capture screen: {e}")
            return False

        for y in range(y_start, y_end, 2): 
            r, g, b = screen.getpixel((x, y))
            if r > 180 and (r - g) > 100:
                print(f"🎯 [Pixel Engine] Crimson error found at ({x}, {y}) -> R:{r}, G:{g}, B:{b}")
                return True
                
        print("[Pixel Engine] Clear! No crimson error color signatures found in the scan path.")
        return False

    def _generate_email_with_fallback(self):
        """Attempts to generate an email, falling back to other classes if 429 occurs."""
        providers = [Tenminemail_com, Anonymmail_net, Byom_de]
        
        for provider_class in providers:
            p_name = provider_class.__name__
            try:
                print(f"Trying to fetch fresh Temp Mail from {p_name}...")
                inbox = provider_class()
                email_address = inbox.email
                print(f"[{p_name}] Address Found successfully: {email_address}")
                return inbox, email_address
            except Exception as e:
                if "429" in str(e):
                    print(f"⚠️ [Rate Limit] {p_name} returned 429. Trying next provider fallback...")
                    continue
                else:
                    print(f"[{p_name}] Error: {e}. Trying next fallback...")
                    continue
        
        print("❌ All temp email providers returned rate limits (429) or connection errors.")
        print("Cooling down execution loop for 45 seconds...")
        time.sleep(45.0)
        return None, None

    def run_registration_loop(self):
        """Handles web registration, forcing coupon entry if a page reset clears memory."""
        inbox = None
        email_address = None
        attempts_with_current_email = 0

        while True:
            print("\n--- Starting Registration Attempt ---")
            
            if inbox is None or attempts_with_current_email >= 3:
                if attempts_with_current_email >= 3:
                    print("Current email attempted 3 times. Wiping and cycling configuration...")
                
                inbox, email_address = self._generate_email_with_fallback()
                if inbox is None:
                    continue 
                attempts_with_current_email = 0

            attempts_with_current_email += 1
            print(f"Using email (Attempt {attempts_with_current_email}/3): {email_address}")

            # Focus Honeygain Tab
            pyautogui.click(self.coords["honeytab"][0], self.coords["honeytab"][1])
            time.sleep(0.5)

            # Route input focus and verify if coupon needs placement
            if not self.coupon_applied:
                print("[Coupon Engine] Coupon field is empty. Injecting coupon code...")
                pyautogui.click(self.coords["applyCouponBtn"][0], self.coords["applyCouponBtn"][1])
                time.sleep(0.3)
                
                print("[Coupon Engine] Tabbing focus into Coupon input box...")
                pyautogui.press('tab')
                time.sleep(0.1)
                pyautogui.write(self.coupon_code, interval=0.02)
                
                print("[Navigation] Moving focus down to email field...")
                pyautogui.press('tab')
                
                self.coupon_applied = True  
                self.page_was_refreshed = False
                
            elif self.page_was_refreshed:
                print("[Navigation] Target page was refreshed. Restoring base focus via click...")
                pyautogui.click(self.coords["createaccEmailBox"][0], self.coords["createaccEmailBox"][1])
                time.sleep(0.2)
                self.page_was_refreshed = False
            else:
                print("[Navigation] Retry run: Relying on existing active keyboard focus...")
                time.sleep(0.2)
                
            # Populate Email Box
            pyautogui.hotkey('ctrl', 'a')
            pyautogui.press('backspace')
            pyautogui.write(email_address, interval=0.02) 

            # Tab to Password Box
            pyautogui.press('tab')
            time.sleep(2.0)
            pyautogui.hotkey('ctrl', 'a')
            pyautogui.press('backspace')
            pyautogui.write(self.secure_password, interval=0.02)

            # Tab to Submission button & execute
            if self.coupon_applied:
                pyautogui.press('tab')
                pyautogui.press('tab')
            else:
                pyautogui.press('tab')
                
            time.sleep(0.2)
            pyautogui.press('enter')
            
            print("Submitting registration...")
            time.sleep(4.0) 

            # Evaluate Layout Response
            if self.is_network_overused():
                print("⚠️ [WARNING] Network Overused detected! Triggering safe extraction sequence.")
                
                pyautogui.hotkey('shift', 'tab')
                time.sleep(0.1)
                pyautogui.hotkey('shift', 'tab')
                time.sleep(0.1)
                pyautogui.hotkey('shift', 'tab')
                
                self.cycle_vpn()
                
                print("[Navigation] Triggering page reload (F5) to clear layout error...")
                pyautogui.press('f5')
                time.sleep(5.0) 
                
                self.coupon_applied = False 
                self.page_was_refreshed = True 
                
                continue  
            
            print("✅ Registration accepted without layout blocks!")
            return email_address

    def execute_docker(self, email_address):
        """
        Clears legacy conflicts via background automated password pipeline and runs 
        the Honeygain container in detached mode (-d).
        """
        print(f"[Docker Engine] Removing any leftover containers named '{self.container_name}'...")
        
        # System authentication automation
        sudo_password = "123" 
        
        subprocess.run(
            ["sudo", "-S", "docker", "rm", "-f", self.container_name], 
            input=f"{sudo_password}\n",
            text=True,
            stdout=subprocess.DEVNULL, 
            stderr=subprocess.DEVNULL
        )
        
        honeygain_start_cmd = (
            f"sudo docker run -d --name {self.container_name} honeygain/honeygain "
            f"-tou-accept -email {email_address} -pass {self.secure_password} -device {self.device_name}"
        )

        print("Switching to terminal window to launch background container...")
        pyautogui.click(self.coords["terminalwindow"][0], self.coords["terminalwindow"][1])  
        time.sleep(0.5)

        print("Executing Docker container in background detached mode...")
        pyautogui.write(honeygain_start_cmd, interval=0.02)
        pyautogui.press('enter')  
        time.sleep(2.0)
        
        pyautogui.write(sudo_password)
        pyautogui.press('enter')
        time.sleep(4.0)

        print("Closing save tab...")
        pyautogui.click(self.coords["closepopupSave"][0], self.coords["closepopupSave"][1])  
        time.sleep(2.0)

    def monitor_data_milestone(self):
        """
        Periodically reloads the dashboard page, repositions via keyboard inputs to 
        focus the credit display, extracts the text via OCR, and exits when the 
        fixed 5.5 MB milestone is reached.
        """
        # --- UI Coordinate Settings ---
        # Plugged your verified values here
        credit_region = (297, 217, 383, 248) 
        
        # Conversion math: 5.5 MB * (0.3 credits / 7.0 MB) ≈ 0.236 credits
        target_credit_gain = round(5.5 * (0.3 / 7.0), 3)
        
        print(f"\n🖥️ [UI Watcher] Monitoring dashboard credits...")
        print(f"[UI Watcher] Target Increase for this session: +{target_credit_gain:.3f} Credits (Fixed 5.5 MB)")
        
        # Focus the browser tab initially
        pyautogui.click(self.coords["honeytab"][0], self.coords["honeytab"][1])
        time.sleep(0.5)
        
        starting_credits = None
        
        while True:
            try:
                # --- RELOAD AND REPOSITION VIEW FOR UPDATED INFO ---
                print("\n🔄 [UI Watcher] Reloading page for updated info...")
                pyautogui.press('f5')
                time.sleep(6.0)  # Wait for page to completely load layout structures
                
                print("⌨️ [UI Watcher] Adjusting viewport position using 'pagedown'...")
                pyautogui.press('pagedown')
                time.sleep(1.5)  # Let layout shifting settle completely
                
                # Take a cropped screenshot of just the credit counter
                screenshot = pyautogui.screenshot(region=(
                    credit_region[0], 
                    credit_region[1], 
                    credit_region[2] - credit_region[0], 
                    credit_region[3] - credit_region[1]
                ))
                
                # Convert to grayscale for clear OCR translation thresholds
                gray_screenshot = screenshot.convert('L')
                
                # Read text from processed block image string
                raw_text = pytesseract.image_to_string(gray_screenshot, config='--psm 6').strip()
                print(f"👁️ [UI Watcher] Raw OCR Scanner Output: '{raw_text}'")
                
                cleaned_text = re.sub(r'[^0-9.]', '', raw_text)
                
                if cleaned_text:
                    current_credits = float(cleaned_text)
                    print(f"🔢 [UI Watcher] Parsed Numerical Value: {current_credits}")
                    
                    # Establish baseline on the first successful read
                    if starting_credits is None:
                        starting_credits = current_credits
                        print(f"📊 [UI Watcher] Baseline established at: {starting_credits} Credits")
                    
                    # Calculate current session delta
                    credit_gain = round(current_credits - starting_credits, 3)
                    print(f"📈 [UI Watcher] Session Progress: +{credit_gain:.3f} / +{target_credit_gain:.3f} Credits")
                    
                    # Check if milestone is met
                    if credit_gain >= target_credit_gain:
                        print(f"\n🎯 [SUCCESS] Credit milestone hit! Gained {credit_gain} credits.")
                        break
                else:
                    print("⚠️ [UI Watcher Warning] Text found, but no numbers parsed. Check box cropping limits.")
                        
            except ValueError:
                print("⚠️ [UI Watcher Error] Failed to convert string to float. OCR reading might be blurry or incorrect.")
            except Exception as e:
                print(f"❌ [UI Watcher System Error] Screen reading failed: {e}")

            # Sleep timer check loop logic execution
            print("⏳ [UI Watcher] Evaluation cycle complete. Sleeping for 120 seconds...")
            time.sleep(120.0)

    def logout_and_reset_layout(self):
        """
        Switches back to the Honeygain dashboard tab, logs out of the active user session,
        and clicks the initial signup link/button to loop back around smoothly.
        """
        print("\n🖥️ [UI Reset] Focusing Honeygain dashboard tab...")
        pyautogui.click(self.coords["honeytab"][0], self.coords["honeytab"][1])
        time.sleep(1.0)
        
        print("[UI Reset] Opening Profile/Account Dropdown Menu...")
        pyautogui.click(self.coords["profile_menu"][0], self.coords["profile_menu"][1])
        time.sleep(0.8)
        
        print("[UI Reset] Triggering 'Log Out' interactive state sequence...")
        pyautogui.click(self.coords["logout_btn"][0], self.coords["logout_btn"][1])
        time.sleep(4.0)  # Safe buffer to wait for dashboard cache clearing and redirection
        
        print("[UI Reset] Navigating back to registration entry point view...")
        pyautogui.click(self.coords["goto_register_btn"][0], self.coords["goto_register_btn"][1])
        time.sleep(2.0)
        
        # Reset internal execution variables for subsequent program integrations
        self.coupon_applied = False
        self.page_was_refreshed = True 
        print("🔄 [System] Dashboard session cleared. Ready for next run cycle.")

    def start(self):
        """Exposes execution thread to run registration, clear vpn, spin up container, audit logs, and log out."""
        # 1. Complete the account setup cycle (handling active VPN overrides if blocked)
        active_email = self.run_registration_loop()
        
        # 2. Kill the VPN line right after registration clears, returning to native ISP connection
        self.stop_vpn()
        
        # 3. Spin up docker container in background detached mode
        self.execute_docker(active_email)
        
        # 4. Watch UI dashboard credit updates until the fixed 5.5 MB target is achieved
        self.monitor_data_milestone()
        
        # 5. Bring focus back to UI layout to execute clean logout macro resets
        self.logout_and_reset_layout()
        print("\nAll tasks finalized. Automation engine exiting safely.")

if __name__ == "__main__":
    # Fire up the engine
    bot = HoneygainAutomation()
    bot.start()
