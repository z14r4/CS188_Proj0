from torch.nn.functional import mse_loss, cross_entropy, log_softmax


def regression_loss(y_pred, y):
    """
    Computes the loss for a batch of examples.

    Inputs:
        y_pred: a node with shape (batch_size x 1), containing the predicted y-values
        y: a node with shape (batch_size x 1), containing the true y-values
            to be used for training
    Returns: a tensor of size 1 containing the loss
    """
    # Use mean squared error between predictions and targets
    return mse_loss(y_pred, y)




def digitclassifier_loss(y_pred, y):
    """
    Computes the loss for a batch of examples.

    The correct labels `y` are represented as a tensor with shape
    (batch_size x 10). Each row is a one-hot vector encoding the correct
    digit class (0-9).

    Inputs:
        y_pred: a node with shape (batch_size x 10)
        y: a node with shape (batch_size x 10)
    Returns: a loss tensor
    """
    # Use the differentiable formulation so loss depends on one-hot labels `y`.
    # This uses the negative log-likelihood: -sum_y y * log_softmax(preds)
    logp = log_softmax(y_pred, dim=1)
    loss = -(y * logp).sum(dim=1).mean()
    return loss



def languageid_loss(y_pred, y):
    """
    Computes the loss for a batch of examples.

    The correct labels `y` are represented as a node with shape
    (batch_size x 5). Each row is a one-hot vector encoding the correct
    language.

    Inputs:
        model: Pytorch model to use
        y_pred: a node with shape (batch_size x 5)
        y: a node with shape (batch_size x 5)
    Returns: a loss node
    """
    # y is one-hot encoded; use negative log-likelihood via log_softmax
    from torch.nn.functional import log_softmax
    import torch
    import numpy as np

    # Handle numpy arrays from autograder
    if isinstance(y, np.ndarray):
        y = torch.from_numpy(y).float()

    logp = log_softmax(y_pred, dim=1)
    loss = -(y * logp).sum(dim=1).mean()
    return loss


def digitconvolution_Loss(y_pred, y):
    """
    Computes the loss for a batch of examples.

    The correct labels `y` are represented as a tensor with shape
    (batch_size x 10). Each row is a one-hot vector encoding the correct
    digit class (0-9).

    Inputs:
        y_pred : a node with shape (batch_size x 10)
        y: a node with shape (batch_size x 10)
    Returns: a loss tensor
    """
    logp = log_softmax(y_pred, dim=1)
    loss = -(y * logp).sum(dim=1).mean()
    return loss
    
