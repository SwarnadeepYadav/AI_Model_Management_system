class ModelError(Exception):
    """Base exception for model-related errors"""
    pass

class ModelNotFoundError(ModelError):
    """Raised when a model is not found"""
    pass

class InvalidModelDataError(ModelError):
    """Raised when model data is invalid"""
    pass

class ModelAlreadyExistsError(ModelError):
    """Raised when a duplicate model ID is detected"""
    pass 

class ModelUpdateError(Exception):
    '''Raised when there is an error updating a model'''
    pass

class ModelDeleteError(Exception):
    '''Raised when there is an error deleting a model'''
    pass

class ModelValidationFailedError(Exception):
    '''Raised when model validation fails'''
    pass

class ModelNotImplementedError(Exception):
    '''Raised when a model method is not implemented'''
    pass

class ModelConnectionError(Exception):
    '''Raised when there is an error connecting to the model database'''
    pass

class ModelSerializationError(Exception):
    '''Raised when there is an error serializing model data'''
    pass

class ModelDeserializationError(Exception):
    '''Raised when there is an error deserializing model data'''
    pass

class ModelAuthenticationError(Exception):
    '''Raised when there is an error authenticating the model'''
    pass

class ModelAuthorizationError(Exception):
    '''Raised when there is an error authorizing the model'''
    pass

class ModelRateLimitExceededError(Exception):
    '''Raised when the model has exceeded its rate limit'''
    pass

class ModelTimeoutError(Exception):
    '''Raised when the model has timed out'''
    pass

class ModelConcurrencyError(Exception):
    '''Raised when there is a concurrency issue with the model'''
    pass
