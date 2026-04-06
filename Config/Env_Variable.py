from dotenv import load_dotenv

def Import_Env_Variable() -> bool:
	return load_dotenv(
		dotenv_path = '/usr/local/src/Config/.env',
		stream = None,
		encoding = 'utf-8',
		verbose = True,
		override = True
	)